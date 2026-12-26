# 零质量时磁二点的三半次幂下界

**条件定理，研究推导待复核。** 用[全列热律](law.md)的单盒版本。若固定 $t>0$ 处 $\mathfrak m(t)=0$，则对任意 $\epsilon>0$，
$$
           \boxed{\qquad
              G_t(R)\ge c_{\epsilon,t} R^{-3/2-\epsilon}
                                            \qquad (R\ge1).
                 \qquad}                                           \tag{1}
$$
这里 $G_t$ 为实际热态的点积磁二点，$R$ 为物理距离。用[三维原格倒数和](../../../ising-to-o-n/work/infrared/inverse.md)的定向数思想，但在连续场的固定个数普通磁腿上作比较，再以[局部磁词的热响应](interior.md)接[任意精度的流磁包](push.md)。原格的最近邻温度差不能当成一份固定正的物理剂量，故不能从该原格结论直接得到 (1)。没有去掉 $\epsilon$，也没有排除零质量支。

## 两枚远腿对任一中性局部词的正弦

记 $x,y$ 为两枚分离点，$q$ 为其它互异位置上的任一固定张平衡单荷表。先在有限格点上，$S_q=\sin(q\cdot\theta)$，$C_q=\cos(q\cdot\theta)$，$g(q)=\mathbb E C_q$，记
$$
 \begin{aligned}
    E&=\operatorname{Cov}(C_{x-y},C_q),&
        I&=\mathbb E[S_{x-y}S_q],\\
    H&=\sum_{u:\ q_u=1}
              \big[g(x-u) g(q+y-u)+g(y-u)g(q+x-u)\big].
 \end{aligned}
$$
点用作荷表时表示该处一枚正荷。则
$$
                    \boxed{\qquad 4 |I|^3\le E\,H^2 .\qquad}        \tag{2}
$$
特别 $(x,y)$ 与 $q$ 的全部磁腿可各乘任意固定正单位，两边同次。

用[双定向数](../../../ising-to-o-n/work/os/direction.md#确定性四端不等式)的无向重数 $m$，记
$$
       B=N_{q+x-y}(m),\quad C=N_{q-x+y}(m),\qquad
                    A_u=N_{q+x+y-2u}(m).
$$
$N$ 是给定散度的定向数。由该处 (2)，**平方** $N_h^2$ 对所有这些分配有一套共同的非负配对展开。把 $B^2-C^2$ 在配对上相减。若 $x,y$ 配在一起则相消。只被 $B$ 允许的配对中，$y$ 配到某个 $u$，同时反转这两枚标签使它被 $A_u$ 允许。只被 $C$ 允许时对 $x$ 同样操作。因此
$$
                    |B^2-C^2|\le \sum_u A_u^2
                                      \le(\sum_u A_u)^2 .
$$
设 $[\cdot]$ 为[定向数内积](../thermal/splice.md#两个真实偏置的定向数比较)的正和，偏置均为零。则
$$
      2|I|=|[B^2-C^2]|,\qquad
      2E=[(B-C)^2],\qquad
      H=[(B+C)\sum_u A_u].
$$
用 $|B^2-C^2|\le |B-C|^{2/3}[(B+C)\sum_u A_u]^{2/3}$ 及 Hölder 即得 (2)。送自由极限与实际格距极限后，(2) 对所有互异位置的普通磁腿仍成立，下文同名符号均已逐腿采用临界单位。

## 在固定倍率规则的距离上读单位荷

固定 $x=0,\ y=Re_1$，略去 $G_t$ 的下标。只看 $G(R/4)/G(R)\le C_1$ 的大距离。由[粗下界](infrared.md)有 $G(R)\ge R^{-3}$。实际正谱使 $\log G$ 凸，故
$$
     -R\,G'(R)/G(R)\le \tfrac43\log C_1 .
$$
由[整空间磁导数](sum.md)及伸缩，取 $y_{\rm th}=3-d$，
$$
    \int V_R(Y_t(z))\,d^3z
       =-\frac{2\Delta+R\,G'(R)/G(R)}{3y_{\rm th}t}\le C .
$$
故在 $R/3\le |z|\le R/2$ 的每个中心可用[局部磁词上界 (2)](interior.md#结论)。

在 $z$ 处放[真实流的磁包](push.md)，宽度 $h\asymp R^{-a}$，$0<a<1$ 待取。对其中任一 $k$ 腿局部词，内部腿互距至少 $c h$，小常数可依赖选定的精度。角流在内部反射下为奇，内部旋转不变，故只需读有限个 $S_q$ 的线性组合。在 (2) 有
$$
      E\le C G(R)R^{-3+\delta} h^{-k\Delta},\qquad
      H\le C G(R)^2 h^{-(k-2)\Delta}
$$
对任意 $\delta>0$。第二式因 $H$ 中每个乘积的两枚外腿分别在两份配对中，各必须接一条至少长 $R/4$ 的边，剩余 $k-2$ 枚局部腿直接用临界 Wick 上盖。第一式取固定 $D=2$ 即够。乘回包系数 $h^{k\Delta-2}$ 并积分，得
$$
  \left| U_t(S_{x-y} j_i(z))\right|
       \le C G(R)^{5/3} R^{-1+\delta/3} h^{-2+4\Delta/3}
                                             + C_A h^A .             \tag{3}
$$
这里真正的流对一份外部 $S_{x-y}$ 的替换误差，正是[纯磁差消去](push.md#只对纯磁差作高阶消去)的单端版。另一端直接用两枚互离磁腿，不需再作第二包。它们的分盒只用固定小壳，常数对所有上述 $R,z$ 一致。该步骤解释了为何不必先假设原流可由一个普通磁偶极生成。

用一枚在 $|z|\le R/3$ 为一、在 $|z|\ge R/2$ 为零的平滑函数，其梯度大小为 $O(R^{-1})$。对真实热态的[单位荷 Ward 式](../thermal/background.md#热表与极限次序)，将此梯度与 $S_{x-y}$ 配对，所得绝对值为 $G(R)$。也可直接在格点角换元后传互离核。因此
$$
           G(R)\le C G(R)^{5/3}
                        R^{1+\delta/3+a(2-4\Delta/3)}
                        + C_A R^{2-aA}.
$$
先取 $\delta,a$ 充分小，再取 $aA>6$，由 $G(R)\ge R^{-3}$ 将最后一项吸收。即得 (1) 在这些距离上成立。

## 恢复任意距离

任给充分大的 $L$，在 $s=L,4L,16L,\ldots$ 上取使 $s^{-3}/G(s)$ 最大者。由[二次幂附近的粗界](infrared.md#用任意精度逼近远处的两流)该最大者存在。令 $R=4s$，比较 $s,4s$ 得 $G(R/4)/G(R)\le4^3$。于是用刚证的固定倍率结论和最大性，
$$
              \frac{L^{-3}}{G(L)}\le
                    \frac{s^{-3}}{G(s)}
                    \le C s^{-3/2+\epsilon}
                    \le C L^{-3/2+\epsilon}.
$$
取 $0<\epsilon<3/2$ 即够。正紧段上的常数也可共用，因为 (1) 的全部输入在此段有统一的紧性及上盖。

由此，若 $M=0$，对每个固定正剂量有
$$
    \sigma_t([0,s])\gtrsim_\epsilon s^{1/2+\epsilon},\qquad
    \widehat G_t(k)\gtrsim_\epsilon |k|^{-3/2+\epsilon},\qquad
    \Psi_t(H)\gtrsim_\epsilon |H|^{4/3+\epsilon}
$$
在相应变量趋零时成立。分别在[磁谱和小纵场的推导](infrared.md#低质量谱和小纵场)中以 (1) 替换原界即可。特别对每个 $0\le\gamma<3/2$，有限的 $\int(1+|x|)^{-\gamma}G_t(|x|)\,d^3x$ 与 $M>0$ 等价。这里只用非零动量的磁响应也行，未由 (1) 得到对数端点。
