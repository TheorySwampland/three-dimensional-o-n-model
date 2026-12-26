# 两根横轴和成对涨落的跳跃上界

**研究推导，待复核。** 用[真子块压强](length.md#设置和结论)的全部记号与极限次序，特别是三维最近邻模型、偶周期磁化率端点、W 和可积二荷纪录。本文另取 $3\le k<N$，因而 $N\ge4$。先固定 $t$ 取热力学、格距极限，再送 $t\to\infty$。选两根不同的横轴 $Y,Z$。以下新公式的四个输入只在前后两对内对称。它们给同一张条件表上两条指定路的交换量，不能从一根横轴的全对称四次式单独读出。

## 从四次响应取出两个方向

取实 $q=P h,\ r=P l$，$h,l$ 连续。置 $R_g=L+M_g$。沿任一条件压强极限 $A$，记
$$
 \begin{aligned}
   B(q,r)={}&
    -D^4 A(g,0)[Y_{R_g q},Y_{R_g q},Z_{R_g r},Z_{R_g r}]\\
    &\qquad-\langle R_g^{1/2}q^2,R_g^{1/2}r^2\rangle_\pi .
 \end{aligned}                                                       \tag{1}
$$
$Y_u$ 在方向槽里表沿第二色的窗 $u$，$Z$ 同理。则 (1) 与严格正的连续纵窗 $g$ 无关。确实在[压强四次式 (3)](length.md#同时改变多个横轴)取横窗 $(s q,u r,0,\ldots)$，取 $s^2u^2$ 系数再除以六即得。能量项有限见[能量测度](edge.md#放大纵窗)。$B(q,q)$ 等于单横轴的 $C_1(q)/3-\|R_1^{1/2}q^2\|_2^2$，因为两根横轴可共同转动。

把 $B(q,r)$ 按两对分别极化，记为对称张量平方上的对称双线性型 $\mathbf B$，即 $\mathbf B(q\otimes q,r\otimes r)=B(q,r)$。记 $\mathbf J$ 为
$$
   J(q)=4\langle q^3,Lq\rangle_\pi-3\mathcal E(q^2,q^2)
$$
的全对称极化。对任意固定有限组测试，逐样本有
$$
 \boxed{\quad
  \mathbf B\preceq\mathbf J,\qquad
  \mathbf B(Q,Q)\ge0\quad
                         \big(\operatorname{rank}Q\le k-1\big).
       \quad}                                                        \tag{2}
$$
在原场的表律下平均，则
$$
           \boxed{\qquad 0\preceq\mathbb E\mathbf B
                                      \preceq\mathbf J .\qquad}      \tag{3}
$$
这里 $Q$ 可带号，秩指有限维测试空间中的实对称矩阵秩。(3) 下界可用[协方差表示](#在原场识别协方差)，无秩限制。

## 真实配对保留全部交换

在固定格点图和 $k$ 色表上按 $tX_g$ 展开场路，定义 $W(\phi,\psi)$、$\mu_a(g,g),T_a$ 如[两份配对](ray.md#两份配对的方差)，其中 $m=t$。先在有限图用
$$
       Q_g(\phi,\psi)=\tfrac12\int
                    (\Delta\phi)^2(\Delta\psi)^2d\mu_a(g,g),\qquad
       I_g(\phi,\psi)=Q_g(\phi,\psi)
                        -t^{-2}\operatorname{Cov}_a(W(\phi),W(\psi)).
$$
协方差只对给定表的场路抽样。场路只要求实色配对，故[有限图 (4)、(6)](ray.md#一根真实端腿的边缘)的等式仍适用。此处不要求 $k$ 色图上的 $J_\gamma$ 有固定符号。由于可取两根不同的横轴，有限图的
$$
    A_a(u,u;v,v)=-t^2\operatorname{cum}_a(Y_u,Y_u,Z_v,Z_v)
$$
只保留了一份指定配对。因而用 $\phi_q=R_g q/g,\ \phi_r=R_g r/g$，得到
$$
 \begin{aligned}
    \lim I_g(\phi_q,\phi_r)
     ={}& B(q,r)+\big\langle R_g^{1/2}(T_g(g\phi_q^2)-q^2),
                      R_g^{1/2}(T_g(g\phi_r^2)-r^2)\big\rangle_\pi .
 \end{aligned}                                                       \tag{4}
$$
写 $\lim$ 时是将各导数与 $A_t$ 共同取限后的等式。具体地，(6) 中前三项由 $T_g$ 的导数分别给出
$$
      \langle g\phi_q^2,T_g(g\phi_r^2)\rangle_\pi,
      \qquad -\int g\phi_r^2 q^2\,d\pi,\qquad
             -\int g\phi_q^2 r^2\,d\pi .
$$
再加 (1) 中的两型之和即为 (4)。以 $g=\lambda\to\infty$，按[平方误差及跳跃量 (2)、(4)](edge.md#放大纵窗)，(4) 右端趋于 $B(q,r)$，$Q_g(\phi_q,\phi_r)$ 的极限趋于 $\mathbf J(q\otimes q,r\otimes r)$。在前两个槽及后两个槽分别极化，同时在任意有限套窗上使用，即得到
$$
       \boxed{\quad
         \lim_{\lambda\to\infty}\lim t^{-2}
            \operatorname{Cov}_a\big(W(\phi_q),W(\phi_r)\big)
            =\mathbf J(q\otimes q,r\otimes r)-B(q,r).
                \quad}                                               \tag{5}
$$
这就证明 (2) 首式。特别是 $\mathbf J-\mathbf B$ 有真实协方差表示。

## 在原场识别协方差

回到 $g=1$。取条件图在原纵场下的磁均值和横向协方差，记为 $M_a,T_a$。在格距极限后置
$$
     H_t(\xi)=M_a(\xi)-t K(1,\xi),\qquad
     U_t(h,h')=t\big(T_a(h,h')-K(h,h')\big).
$$
这些量有所有固定强度的一致指数矩，可以取联合分布极限 $H,U$。确实 $H_t$ 用条件 Jensen 及物理场高斯性，$U_t$ 则用[逐表压强 (3)](response.md#物理压强和逐表压强)。该处的四次展开只用正规界及横轴反号，在 $k$ 色的条件图上也成立。物理母函数先送格距以后恰给高斯值。对负的实二次参数从零沿纯虚横源移动，由实锥无零及反号对称，对数分支仍为实。

用 $\mathscr H_X$ 表 $H(\xi)$ 的闭线性张成。由[真子块的纵向线性](length.md#对齐时的导数和预解式)，条件纵向方差的均值趋零，故 $H$ 是以 $K$ 为协方差的中心高斯。对任意连续实 $\xi$，
$$
       \mathbb E U(h,h)H(\xi)=\int \xi q^2\,d\pi,\qquad
                        q=P h.                                      \tag{6}
$$
可由条件横向反号、物理三阶累积量为零和 $-\partial_\xi T_1(h,h)=\int\xi q^2d\pi$ 直接得到，符号由对纵源微分时条件均值项移到另一侧给出。同理，物理混色四阶累积量为零、给定表时两根横轴之间的协方差及各自均值都为零，所以
$$
           \mathbb E U(h,h)U(l,l)
              =\mathbb E B(q,r)+
                         \langle R_1^{1/2}q^2,R_1^{1/2}r^2\rangle_\pi .
$$
最后一项是 (6) 给出的两份投影的内积，因为 $R_1=P^{-1}$，$P^{1/2} C(D)$ 在 $L^2(\pi)$ 中稠密。故记 $\widetilde U=U-\operatorname{proj}_{\mathscr H_X} U$ 后有
$$
     \boxed{\qquad
           \mathbb E B(q,r)=
                    \mathbb E\big[\widetilde U(h,h)\widetilde U(l,l)\big].
            \qquad}                                                 \tag{7}
$$
极化即证 (3) 的下界。

特别地可以继续比较不同的 $k$。若 $2\le k_1<k_2<N$，取两组嵌套的前若干色，$U^{(k_2)}$ 是 $U^{(k_1)}$ 在较少资料上的投影，横轴取同一根。该说法在有限格图就是条件期望塔式，因为两套资料下横磁均值都为零。条件期望的二次范数比较可先传至固定 $t$ 的共同条件律，再用指数矩传至大场。两套 $H$ 的极限相同，皆与相应物理纵磁中心量二阶差为零。故 (7) 中的残余协方差作为对称张量平方上的型随 $k$ 不增。$k_1=2$ 时用 (7) 的右边作定义，仍有上述比较。

## 用多个横向实源或纯虚源

固定 $j\le k-1$，取实连续窗 $h_i$，$q_i=P h_i$，及实数 $z_i$。写 $Q=\sum_{i=1}^j z_i q_i\otimes q_i$，$d_Q=\sum_i z_i q_i^2$。在原纵场的条件图加入
$$
             X_\xi+\sum_{i=1}^j\sqrt{2t z_i}\,Y^i_{h_i},
$$
每项各用一根横轴，负号用纯虚根。由横轴各自反号，非零项的各横向次数皆为偶数。与上节同一压强计算给出
$$
 \mathbb E\exp\left\{
    H(\xi)+\sum_i z_i U(h_i,h_i)-
      \tfrac12\left[
          K(\xi,\xi)+2\langle \xi,d_Q\rangle_\pi+
                    \|P^{-1/2}d_Q\|_2^2+\mathbf B(Q,Q)\right]\right\}=1 .
                                                                         \tag{8}
$$
具体地，扣掉物理高斯横向二次项及纵向线性项。每个单横轴的四次项是 $-z_i^2 C_1(q_i)/6$。两不同轴的二、二次项由 (1) 给出
$$
        -z_i z_l\left[
               B(q_i,q_l)+\langle P^{-1/2}q_i^2,
                                  P^{-1/2}q_l^2\rangle_\pi\right]
                           \qquad(i<l).
$$
三次项给 $-\langle\xi,d_Q\rangle_\pi$，纵向二次项消失。余项以正规界为 $O(J_t/t)$，$J_t$ 如[真子块正规族](length.md#一个共同的正规族)。所有所需指数矩可先按单横轴情形取得，再用 Hölder 保证这里的一致可积。

将所有 $z_i,\xi$ 同乘任意正常数。若方括号在正概率上小于某个负常数，在其中再限制一次项有界，送该倍数到无穷就矛盾。可先对可数个 $z_i,\xi$ 同时使用。取 $P^{1/2}\xi$ 逼近 $-P^{-1/2}d_Q$ 即得 $\mathbf B(Q,Q)\ge0$。最后对任意给定有限维测试空间用系数稠密性和实谱分解，证明 (2) 次式。

## 固定多项跳跃读数的上界

例如 $Q=\sum_{i=1}^n z_i q_i\otimes q_i$，这次不限制 $n$。由 (3) 即得
$$
      \mathbb E\left|\sum_i z_i\widetilde U(h_i,h_i)\right|^2
        \le\lim_{\lambda\to\infty}\frac\lambda2
         \iint\left(\sum_i z_i(q_i(x)-q_i(y))^2\right)^2
                                     \pi(dx)P_\lambda(x,dy).
$$
右端把所有带号系数先相加再平方。注意本页的取表条件是 $k<N$，故没有在全物理图上把给定资料扩展成一个相同模长约束，也没有由上述协方差比较直接消去非零跳跃核。
