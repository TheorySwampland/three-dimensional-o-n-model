# 用三枚同窗磁腿与另一枚弱腿定标

**研究推导，待复核。** 沿用[带场特征函数](character.md)的有限铁磁球面图、实背景和共同空轴。$Z,U$ 是两枚非负磁窗。这次两窗的方差都不预设上界，尤其允许第一窗的方差很大、四阶亏损本身不受控。只收
$$
     a=-\operatorname{cum}(Z,Z,Z,U)/6,\qquad
     b=-\operatorname{cum}(U,U,U,Z)/6,\qquad
     L=\min\big\{a\mathbb E U^2,b\mathbb E Z^2\big\}.
$$
两数 $a,b$ 非负。对任意实数 $x,y$，置 $h=|xy|$，有
$$
 \boxed{\begin{aligned}
    -4\sqrt{ab}&\le -\operatorname{cum}(Z,Z,U,U)
                      \le4\sqrt{ab}+C L^{2/3},\\
    \log\mathbb E e^{xZ+yU}
       &\le \tfrac12\mathbb E(xZ+yU)^2
                    + C h\min\{h L^{2/3},\sqrt{h L}\}.
 \end{aligned}}                                                     \tag{1}
$$
常数绝对。尤其 $a=0$ 或 $b=0$ 时，不需另加有号交叉误差。此处 $a$ 只带一枚 $U$，$a\mathbb E U^2$ 在两窗先后独立放缩下有相同的三次齐次性。

## 过渡矩阵的另一项求和

用[两窗的行列式](character.md#从行列式的模到谱计数)，矩阵沿用 $D,E,J$。每个逼近内记
$$
             r_j=s_j(J)^2,\qquad l_j=s_j(JD).
$$
奇异值降序列出，不足补零。在逼近极限，
$$
     \operatorname{tr} J^{\mathsf T} J\to\mathbb E Z U,\qquad
          \sum_j l_j^2\to a,\qquad\|EJ\|_{\rm F}^2\to b,
$$
且
$$
     4\operatorname{tr}(D J^{\mathsf T} E J)+2\sum_j r_j^2
                            \ \longrightarrow\ -\operatorname{cum}(Z,Z,U,U).
$$
直接按[四次迹词](line.md#发散的方差只留在一个对角块)展开即可。关键是
$$
         \boxed{\qquad
              \limsup\sum_{j\ge1} j r_j^3\ \le\ C L .
           \qquad}                                                  \tag{2}
$$
由此 $r_j\lesssim L^{1/3}j^{-2/3}$ 按上极限成立，且 $\limsup\sum_{j>m} r_j^2\lesssim L^{2/3}(m+1)^{-1/3}$。对另一个迹词作 Cauchy 即得 (1) 第一行。

证明 (2) 时，先把 $U$ 的方差归一至一，$Z$ 再乘正数使 $a\le1$。若方差为零结论直接成立。只需在这两个条件下得到绝对常数上界，再按三次齐次性放回即可。$a=0$ 时允许将 $Z$ 放大任意倍，最后令倍数趋于无穷。缩放磁窗时使用同一套逼近，只将变量相应放缩，故矩阵范数也按所写齐次性变化。最后两窗互换，取较小的一项。

在充分靠后的逼近上，$\|E\|_{\rm F}+\|JD\|_{\rm F}\lesssim1$。取
$$
        M(t)=J(I+t^2D^2)^{-1}J^{\mathsf T},\qquad
        N(t)=JtD(I+t^2D^2)^{-1}J^{\mathsf T}.
$$
先有 $r_1\lesssim1$。由[带场实方差](compact.md#过渡矩阵)，
$$
 \begin{gathered}
     \|M(1)\|_{\rm F}\le \|E\|_{\rm F}+\|N(1)\|_{\rm F}+o(1)
                         \lesssim1+\sqrt{r_1},\\
      0\preceq J J^{\mathsf T}-M(t)
                        \preceq t^2(JD)(JD)^{\mathsf T}.
 \end{gathered}
$$
在下行取 $t=1$ 后合用即可。

令 $K$ 为一个固定的大整数，稍后只按原图选择。取 $1\le k\le K$ 和 $0<t\le C_* K$。由
$$
          s_{2j-1}(N(t))\le t l_j\sqrt{r_j}
$$
及[特征函数计数 (3)](character.md#从行列式的模到谱计数)，
$$
      n_{t M(t)}(z)\lesssim k+z^{-2}
                  +t^4 z^{-2}\sum_{j\ge k} l_j^2 r_j
                                 \qquad(z\ge K^{-1/2}).
$$
这里只在 $|b'|\le2\sqrt K$ 上使用带场特征函数，$b'$ 为第二窗 Fourier 变量，把该文计数证明中的紧区间相应改换即可。误差取至多一，常数不依赖 $K,C_*$ 或 $\mathbb E Z^2$。取 $W_k=\sum_{j\ge k} l_j^2 r_j$，在
$z=k^{-1/2}(1+t^2\sqrt{W_k})$
使用计数，再用 $J J^{\mathsf T}-M(t)$ 的半正定上界。对一个充分大的绝对整数 $m$，
$$
        r_{m k}\le C_2
             \left(\frac1{\sqrt k t}
                +\frac{t}{\sqrt k}\sqrt{W_k}
                              + t^2 l_k^2\right).
$$
当 $r=r_{m k}>1/K$，取 $t=2C_2/(\sqrt k r)$，预先取 $C_*=2C_2$ 即可。移项后得
$$
                 k r_{m k}^3\lesssim r_{m k}\sqrt{W_k}+l_k^2.       \tag{3}
$$

## 尾和

写 $S=\sum j r_j^3$。由单调性 $S\lesssim_m r_1^3+\sum k r_{mk}^3$。取 $K\ge (1+2\mathbb E ZU)^3$ 充分大，因为 $\sum r_j\to\mathbb E ZU$，可用 $r_j\le(\sum r_i)/j$ 将 $k>K$ 的部分上控为绝对常数。$k\le K,\ r_{mk}\le1/K$ 的部分也有绝对上界。故由 (3) 只需估计
$$
             \sum_k r_k\sqrt{W_k}
                        \lesssim \sqrt{S}\big(\sum_j l_j^2\big)^{1/2}.
                                                                    \tag{4}
$$
按二进块 $I_a=[2^a,2^{a+1})$，置
$$
        R_a=2^{2a/3} r_{2^a},\qquad
                  L_a=\left(\sum_{j\in I_a}l_j^2\right)^{1/2}.
$$
则 $\sum R_a^3\lesssim S$。把尾和先按二进块拆开再开根，上界为各块的平方根之和。于是 (4) 左边至多
$$
             \sum_{b\ge a\ge0} 2^{-(b-a)/3}
                             R_a L_b \sqrt{R_b}.
$$
固定 $b-a$ 用指数 $3,2,6$ 的 Hölder，再对几何级数求和即得 (4)。故 $S\lesssim 1+\sqrt S$，完成 (2)。

## 两份单窗的余项

照[两份亏损的吸收](hardy.md#交叉项使用单窗的剩余亏损)操作，略去 $J$ 的前 $k$ 个奇异项，余下为 $J_0$。那一段的估计只用了
$$
        \sum_{j\le k}r_j,\qquad \|J_0\|_{S_4}^4=\sum_{j>k} r_j^2
$$
以及单窗的真实对数余项，无须 $\|D\|_{\rm F}$ 有上界。按 (2) 它给出的总误差上界为
$$
                C h \left(L^{1/3}k^{1/3}+
                             h L^{2/3}(k+1)^{-1/3}\right).
$$
$h L^{1/3}\le1$ 时取 $k=0$，否则取 $k=\lceil(h L^{1/3})^{3/2}\rceil$，即得 (1) 的第二行。
