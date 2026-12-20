# 以分开的两个负荷传递三荷读数

采用[三荷的边界幂](third-boundary.md)的三维最近邻零场铁磁 XY，普通自由立方盒热力学极限，固定 $\beta_\chi\le\beta\le\beta_m$。$o$ 为原点，距离为最大范数。写
$$
 \begin{gathered}
  G_i=G(i),\quad K_i=K(i),\quad A_i=A(i),\quad
  H(i,j)=c(2o-i-j),\quad F(i,j)=a_{3o-i-j},\\
  R_n=2^n,\quad g_n=g(R_n),\quad a_n=\sqrt{k_2(R_n)},\quad
  w_n=R_n^3 a_n^2,\quad P_n=R_n^3 g_n a_n,\quad
  V_n=R_n^3\sqrt{k_3(R_n)g_n}.
 \end{gathered}
$$
这里 $A_i$ 是普通单臂一访，$a_n$ 仅为方便记轴上二荷平方根，$a_P$ 的下标是荷表时仍表示普通远端系数。

## 结论

只在本页假设二荷的**全部二进尺度合格**。即存在某个固定 $0<\lambda<3/2$、$C<\infty$，满足
$$
                 \sqrt{w_i}\le C\,2^{\lambda(j-i)}\sqrt{w_j}
                       \qquad(0\le i\le j).                           \tag{1}
$$
则
$$
 \boxed{\qquad
       \sum_{n\ge1} V_n \frac{\sum_{l\le n} P_l}{P_n}=\infty .
 \qquad}                                                            \tag{2}
$$
这里及以下的尺度求和从非负指标开始。无须假设磁场四点满足 Wick 分解。

* 若 $P_i/P_n\lesssim 2^{-\delta(n-i)}$ 对 $i\le n$ 成立，$\delta>0$，则 $\sum_n V_n=\infty$。
* 若 $g(r)\asymp r^{-3/2}(\log r)^p$ 且 $k_2(r)\asymp r^{-3}(\log r)^q$，则 $\sum_n n V_n=\infty$。例如不可能对某个 $\epsilon>0$ 有
  $$
              k_3(r)g(r)\lesssim r^{-6}
              (\log r)^{-4}(\log\log r)^{-2-\epsilon}.
  $$
  确实 (1) 自动成立，$q\ge-1$ 因 $Y_R\to\infty$，且 $p>q/2$ 因 $K=o(G^2)$。于是 $P_n\asymp n^{p+q/2}$，指数严格超过 $-1$。

## 保留两枚不同的负端

在任意 $i,j,u,v$ 上，允许重合，有
$$
 \boxed{\quad
    F(i,j) H(u,v)
     \le H(i,j)F(u,v)
           + c(3o-i-j-u)A_v+c(3o-i-j-v)A_u .
 \quad}                                                             \tag{3}
$$
事实上两份流取 $3o-i-j-x$ 和 $2o-u-v$，差向有 $o+u+v-i-j-x$。反转通到 $x$ 的迹，按三枚正端分别记账，除以 $G(x)$ 再送 $x$ 远即可。均可先在有限自由图交换。另由[异根三荷界 (1)](three-shell.md#不同根的一次损失)，
$$
             0\le F(i,j)/H(i,j)\le\min(t(i),t(j)),
                       \qquad t(i)=A_i/G_i .                         \tag{4}
$$

## 同一壳上的比较

由[多标记驻留 (3)](residence-power.md#结论)和 (1)，在固定倍的 $R=R_n$ 厚壳上，
$$
          G_i\asymp g_n,\qquad A_i\asymp\sqrt{K_i}\asymp a_n .
$$
用[分离三点的下界](harmonic-bridge.md)于 $(u_n,v_n)=(R e_1,2R e_1)$，得
$$
                H(u_n,v_n)\gtrsim g_n a_n .
$$
写 $L_n=F(u_n,v_n)/H(u_n,v_n)$。由共同立方对称性，取任意带号坐标轴都给相同的 $L_n$。可选固定正整数 $b$ 使
$$
                    |L_n-L_{n+1}|\le C\,V_{n-b}/P_n
$$
对所有充分大的 $n$ 成立。为证，在 (3) 对两对作双向比较。给定这两个尺度，四个标签都取在同一正半轴。一张离原点约 $R/2$ 的整镜面把 $o$ 与全部负端隔开，三个负端在反射平方范数里的每个普通配对均至多为 $C g_n$。由反射 Cauchy–Schwarz 和[普通复 Wick 上界](../../sector/matching.md)，
$$
               c(3o-i-j-u)\lesssim \sqrt{k_3(R_{n-b})}\,g_n^{3/2}.
$$
允许各负端相互重合。误差项还乘一个至多 $C a_n$ 的一访。两边除以两个三点的积，下界为 $c(g_n a_n)^2$，得到所述比较。

## 向同点传递

给定 $R\le |i|<2R$，选择 $i$ 的一个带号最大坐标方向 $e$。令 $u=R e,\ v=2R e$，取法向为 $e$、离原点约 $R/2$ 的整面反射 $\vartheta$。在 (3) 令 $j=i$，只使用所写的方向。对 $z=u,v$ 有
$$
       c(3o-2i-z)^2
              \le K_3(\vartheta o)c(2i+z-2\vartheta i-\vartheta z)
              \le C k_3(R_{n-b}) a_n^2 g_n .
$$
最后是[镜后加一枚同号端 (5)](harmonic-chart.md#反射后多放一个标签)。放大固定 $b$ 后可使同一尺度适用于全部比较。因此
$$
       \frac{F(i,i)}{K_i}
             \le L_n
                + C\frac{\sqrt{k_3(R_{n-b})g_n}\,a_n^2}
                      {a_n^2 (g_n a_n)}
             \le L_n+C\,V_{n-b}/P_n .                              \tag{5}
$$
以分开的负荷作中介的用处在于 (5) 的分母有一份 $g_n a_n$。若一开始就取两对同点标签，这里会多支付 $g_n/a_n$。

## 尺度求和

由 (4) 和[零融合](../../xy-threshold/zero.md#定理)，$L_n\to0$。将相邻尺度比较向外求和并代入 (5)，
$$
       \sum_{R_n\le|i|<2R_n}\frac{F(i,i)}{t(i)}
             \le C P_n\sum_{m\ge n}\frac{V_{m-b}}{P_m}.
$$
左侧对 $n$ 的和必发散，由[同点发散](third-diagonal.md#结论)即得。右侧换序，因 $P_m$ 在任意固定步长上可比，起始有限项不影响发散，得到 (2)。
