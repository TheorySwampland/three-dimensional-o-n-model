# 过渡矩阵的端点求和与两份单窗的余量

**研究推导，待复核。** 继续[带场特征函数](character.md)的有限图，仍只要求空轴非负磁窗 $Z,U$ 的二阶矩有界，第一窗有 $-\operatorname{cum}_4 Z\lesssim\eta^4$，$0<\eta<1/2$。以下常数仅依赖这两个上界。对全体实 $x,y$，置 $h=|xy|$，有
$$
 \boxed{\quad
       \log\mathbb E e^{xZ+yU}
          \le\tfrac12\mathbb E(xZ+yU)^2+
                  C h\min\big\{1,\eta^2 h,(\eta^4 h)^{1/3}\big\}.
        \quad}                                                       \tag{1}
$$
因而 $h=o(\eta^{-4})$ 即足以使误差为 $o(h)$。特别在 $|x|,|y|\lesssim\eta^{-1}$ 时，误差系数为 $O(\eta^{2/3})$。若 $h=0$ 直接用单窗。另对 $t>0$，
$$
 \boxed{\quad
    0\le\mathbb E ZU-\frac{\mathbb E_{tZ}U}{t}
                            \lesssim\min\{1,\eta^2t\}.
       \quad}                                                       \tag{2}
$$
下文先对奇异值计数中的两个矩阵分别选择截断，再在有号场估计中保留单窗的亏损。仅用[特征函数给出的计数 (3)](character.md#从行列式的模到谱计数)，不需该文的递推。

## 四阶加权和

所有矩阵取该文 (2) 的含义，$s_j$ 为按大到小排列的奇异值，不足补零。令
$$
           d_j=s_j(D),\qquad r_j=s_j(J)^2 .
$$
先固定图和 $\eta$，对充分靠后的实稳定行列式逼近，有
$$
      \boxed{\qquad
                   \sum_{j\ge1} j^2 r_j^4 \lesssim \eta^4 .
              \qquad}                                               \tag{3}
$$
实际上 $d_j$ 可以极不均匀。取待定常数 $0<\delta<1$，对 $1\le k\le \eta^{-4}$ 令
$$
           t=\frac{\delta}{d_k\vee\eta^2}.
$$
则 $t\le\eta^{-2}$，而 $t d_j\le\delta$ 对 $j\ge k$ 成立。令
$$
  M=J(I+t^2D^2)^{-1}J^{\mathsf T},\qquad
  N=JtD(I+t^2D^2)^{-1}J^{\mathsf T}.
$$
从 $tD(I+t^2D^2)^{-1}$ 去掉 $|D|$ 最大的 $j-1$ 个模式后，余项算子范数至多 $\delta$，故对 $j\ge k$，
$$
                    s_{3j-2}(N)\le\delta r_j
$$
由三矩阵乘积的奇异值不等式得到。对 $z\ge\eta^2$，用[谱计数 (3)](character.md#从行列式的模到谱计数)于 $A=E-tN,\ B=tM$。由 $\|E\|_{\rm F}\lesssim1$，逼近误差取至多一，得
$$
            n_B(z)\ \lesssim\
                  k+\frac1{z^2}+
                  \frac{t^2\delta^2}{z^2}\sum_{j\ge k}r_j^2.          \tag{4}
$$
确实先用 $s_{2j-1}(A)\le s_j(E)+t s_j(N)$，对 $N$ 的前 $3k$ 个奇异值每个只付常数，后面按平方求和。取
$$
           z=k^{-1/2}\left(1+t\delta\sqrt{\sum_{j\ge k}r_j^2}\right)
                   \ge\eta^2 .
$$
则 $n_B(z)\le C k$。又 $M\succeq\frac12 J P J^{\mathsf T}$，其中 $P$ 略去 $|D|$ 最大的 $k-1$ 个模式。因此对一个固定整数 $a$，不依赖 $\delta$，
$$
              r_{ak}
                 \lesssim k^{-1/2}\left(
                      \frac{d_k\vee\eta^2}{\delta}
                        +\delta\sqrt{\sum_{j\ge k}r_j^2}\right).
                                                                    \tag{5}
$$

置 $L=\sum_j j^2 r_j^4$。由 $r_j$ 递减，
$$
       L\lesssim_a r_1^4+\sum_{k\ge1} k^2 r_{ak}^4.
$$
第一项为 $O(\eta^4)$，见[带场实方差 (2)](../largefield/gauss.md#两个正方向之间的矩阵)。后面 $k>\eta^{-4}$ 时，因 $\sum r_j\lesssim1$ 得 $r_{ak}\lesssim 1/k$，故这段也是 $O(\eta^4)$。余下按 (5) 求和，
$$
            L\lesssim_a
                 \delta^{-4}\eta^4+
                     \delta^4\sum_k\left(\sum_{j\ge k}r_j^2\right)^2.
$$
这里用了 $\sum d_k^4\lesssim\eta^4$。以 $B_k=\sum_{j\ge k}r_j^2$ 记尾和，则
$$
        \sum B_k^2
           =\sum k(B_k^2-B_{k+1}^2)
           \le 2\sum k r_k^2 B_k\le2\sqrt{L\sum B_k^2}.
$$
取足够小的固定 $\delta$，吸收即得 (3)。

## 单弱腿

由 (3) 及单调性，
$$
       r_j\lesssim \eta j^{-3/4},\qquad
       \sum_{j\le l} r_j\lesssim\eta l^{1/4},\qquad
       \sum_{j> l} r_j^2\lesssim \eta^2(l+1)^{-1/2}.                 \tag{6}
$$
按 $\operatorname{rank}\mathbf1_{\{|D|>1/s\}}\lesssim\eta^4 s^4$，得
$$
             \operatorname{tr}(J\mathbf1_{\{|D|>1/s\}}J^{\mathsf T})
                          \lesssim\min\{1,\eta^2 s\}.
$$
而 $\operatorname{tr}(J J^{\mathsf T}-M(t))$ 至多为
$$
        \int_0^1 2u\operatorname{tr}
            (J\mathbf1_{\{|D|>u/t\}}J^{\mathsf T})\,du
                           \lesssim\min\{1,\eta^2t\}.
$$
这次保留了 $2u$，不出现对数。送逼近极限，左端即为 (2) 的差。

## 交叉项使用单窗的剩余亏损

记 $J_0$ 为 $J$ 略去前 $l$ 个奇异项后的部分，允许 $l=0$。写
$$
 R_D=(I+\mathrm i xD)^{-1},\quad R_E=(I+\mathrm i yE)^{-1},
     \quad F=R_D J^{\mathsf T}R_E J,\quad
          F_0= R_D J_0^{\mathsf T}R_E J_0.
$$
按[迹范数分项](character.md#有号场的上界)及 (6)，
$$
       \|F-F_0\|_{S_1}\lesssim\eta l^{1/4},\qquad
           \|F_0\|_{\rm F}^2\le\|J_0\|_{S_4}^4
                         \lesssim\eta^2(l+1)^{-1/2}.
$$
在 $D,E$ 各自的特征基上读 $J_0$。对实 $u,v$，
$$
     \left|\Re\left(\frac1{(1+\mathrm i u)(1+\mathrm i v)}-1\right)\right|
             \lesssim\min(1,u^2)+\min(1,v^2) .
$$
因此以 $L_D=\sum_j\min(1,x^4 s_j(D)^4)$、$L_E=\sum_j\min(1,y^4 s_j(E)^4)$，有
$$
 \begin{aligned}
     |\Re\operatorname{tr} F_0-\operatorname{tr}(J_0^{\mathsf T}J_0)|
           \lesssim\|J_0\|_{S_4}^2\sqrt{L_D+L_E}.
 \end{aligned}
$$
这里分别在两侧的对角元上用 Cauchy，平方和至多为 $\|J_0\|_{S_4}^4$。

同一逼近中的第一份单窗对数模是
$$
       \tfrac12\sum_j\log(1+x^2d_j^2)
            \le\tfrac12 x^2\operatorname{tr}D^2-c L_D
$$
由 $u-\log(1+u)\gtrsim\min(1,u^2)$ 对 $u\ge0$ 得到，第二份同理。交叉行列式用
$$
 \log|\det(I+xy F)|
     \le xy\Re\operatorname{tr} F_0+
              C h\|F-F_0\|_{S_1}+C h^2\|F_0\|_{\rm F}^2 .
$$
在首项换回完整的二次项 $xy\operatorname{tr}(J^{\mathsf T}J)$ 时，先付 $C h\eta l^{1/4}$ 补前 $l$ 项，再把
$C h\|J_0\|_{S_4}^2\sqrt{L_D+L_E}$
用两份单窗的 $c(L_D+L_E)$ 和 $C'h^2\|J_0\|_{S_4}^4$ 吸收。送逼近极限，总误差上界为
$$
                  C h\big(\eta l^{1/4}
                             +h\eta^2(l+1)^{-1/2}\big).
$$
$h\eta\le1$ 时取 $l=0$，否则取 $l=\lceil(h\eta)^{4/3}\rceil$，再与任意剂量下 Hölder 的 $O(h)$ 上界取小，即得 (1)。
