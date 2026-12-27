# 逐档计数两种荷源的倒根

**研究推导，待复核。** 本页用[反向短弧](pairlaw.md#结论)给[双侧单腿的逐档界](../harmonic/bilateral.md#结论)另一证明，不需要计算角根谱隙。这里选取两段靠近反向场的实角，弧长由附近的根数决定。比较行列式时直接用两个角的预解式之差，避免对每一枚根重复收取全部交叉项。

## 结论

仍令 $L=G(f,w)>0$，将 $Z(u f/L,w)$ 负实根的模倒数按重数列为 $\gamma_j$。写
$$
           q=\frac{\sqrt{R_f R_w}}{L^2},
                 \qquad m=\frac M{L^2}=\sum_j\gamma_j^2.
$$
在任意零场有限铁磁球面图，$N\ge2$，有数值常数 $C$ 使
$$
       \boxed{\qquad
         \#\{j:\gamma_j\ge t\}
              \le C\min\{t^{-1},q\,t^{-4}\}\qquad(t>0).
          \qquad}                                                  \tag{1}
$$
因此
$$
 \boxed{\qquad
   m^6\le C\frac{R_f R_w}{L^4},\qquad
   m\le C\min\left\{
          \left(\frac{\sqrt{D_f} R_w}{L^3}\right)^{2/11},
          \left(\frac{\sqrt{D_fD_w}}{L^2}\right)^{1/5}
                   \right\}.
   \qquad}                                                         \tag{2}
$$
第一项允许交换 $f,w$。比[只用第一零点](pairlaw.md#结论)的幂更大。对任意 $1<p<4$，另有
$\sum_j\gamma_j^p\le C_p q^{(p-1)/3}$。这些结论只从 (1) 积分，分界取 $q^{1/3}$，再用 $R_f^2\le D_f M$ 及其交换式。空表或 $q=0$ 时由所引结果直接成立。

## 固定一个量级

取 $L=1$。因 $\sum_j\gamma_j\le1$，只须对每个固定 $0<t\le1$ 证明 $[t,2t]$ 内根数至多 $C q/t^4$，再向大处二进求和。按[两窗缩放](pairlaw.md#结论)取
$$
                  R_w=q/t,\qquad R_f=q t .
$$
沿用[行列式 (4)](pairlaw.md#两个相反符号的方向)的逼近下标 $n$ 与两个主块 $A,B_0$、交叉块 $C$。在各自本征基中，令 $\alpha_i$ 为 $A$ 的谱，$a_i$ 为 $C$ 相应行的平方模；另将 $B_0$ 的谱和 $C$ 的相应列平方模也列入同一表 $(\alpha_i,a_i)$。只在数根时用 $A$ 的一份谱，不数零。设
$$
           y_i=\alpha_i/t,\qquad
           e_i=\frac{\alpha_i a_i}{(1+y_i)^2}.
$$
[交叉项的二次差分](pairlaw.md#只给穿过主块的交叉项付费)取 $s=1/t$，保留其中两个分母，就有
$$
                     \limsup_n\sum_i e_i\lesssim q t .             \tag{3}
$$
这里没有使用 $\alpha_i\lesssim t$。

记 $n_t(A)$ 为 $A$ 在 $[t/2,3t]$ 内的本征值数。原表在 $[t,2t]$ 内的根数至多为
$\liminf_n n_t(A)+2 R_w/t$。具体地，[主块比较 (5)](pairlaw.md#两个相反符号的方向)将未加背景的根表换成 $A$ 的表，每个值只会下降，全部降幅之和至多 $R_w+o_n(1)$。原表的每个指定根在逼近上可取趋于它的根，故掉到 $t/2$ 以下时各付 $t/2-o_n(1)$。剩下的代价 $2R_w/t\le2q/t^4$。因此以下只数 $1/2\le y_i\le3$ 内的 $A$ 谱。

## 比较两个角

在 $[1/2,3]$ 取 $x$，置 $r=1/(t x)$。对 $0<\delta\le1/10$，令
$$
     u_j=r e^{\mathrm i(\pi-j\delta)},\quad v_j=\bar u_j,\qquad
     X_j=(I+u_j A)^{-1},\quad Y_j=(I+v_j B_0)^{-1},\qquad j=1,2 .
$$
[实角斜率](pairlaw.md#固定半径上的斜率)的证明给 $-\Phi'(\theta)\le C r$。固定 $t$ 以后，$r$ 在正实紧段上，$Z$ 在所用的共轭参数上为正，逼近紧集一致。因此
$$
 \log|P_n(u_2,v_2)|-\log|P_n(u_1,v_1)|
                            \le C r\delta+o_n(1)                   \tag{4}
$$
对 $x,\delta$ 一致。

在[Schur 补](pairlaw.md#第一零点产生的变化)中，令
$W(X,Y)=\det(I+r^2 X C Y C^\top)$。先比较
$$
 \frac{W(X_2,Y_1)}{W(X_1,Y_1)}
 =\det\left[I+r^2(X_2-X_1)C
           (Y_1^{-1}+r^2 C^\top X_1 C)^{-1} C^\top\right].
$$
同样可换角色再改动 $Y$。上式的逆阵范数至多 $C_0/\delta$。事实上 $X_1$ 的每个本征值都在辐角 $[-\pi+\delta,0]$ 的扇形内。$Y_1^{-1}$ 是单位阵加同一扇形中的矩阵，故旋到该扇形的角平分线上读实部，至少有 $\sin(\delta/2)I$。用 $X_2,Y_1$ 的组合或共轭扇形也适用。因此这些比都存在。

用对角基，
$$
     |(X_2-X_1)_{ii}|
          \le \frac{C_1\delta\, y_i}{(x-y_i)^2+\delta^2}.
$$
确实分子至多 $r\delta\alpha_i$，两个分母平方为 $(1-r\alpha_i)^2+2r\alpha_i(1-\cos(j\delta))$。在比值中循环移位，将 $X_2-X_1$ 的对角元绝对值开根分到两份 $C$ 上，额外相位不影响范数。和另一主块合计，两次行列式中的单位阵增量之迹范数和至多
$$
   C_2 t^{-3}\sum_i
              \frac{(1+y_i)^2 e_i}{(x-y_i)^2+\delta^2}.             \tag{5}
$$
若此量小于 $1/2$，两次改变所产生的对数模误差合计至多为其两倍。

## 根数决定弧长

以下 $n$ 充分大，$\operatorname{tr}A\le2$，故 $n_t(A)\le4/t$。固定小数值 $\epsilon>0$，对上述范围内的每个 $A$ 谱点 $x$，取最大整数 $m_x\ge1$ 使
$$
    \#\{y\text{ 属于所数的表}:|y-x|\le\epsilon t m_x\}
                                                \ge m_x .
$$
根按重数计。取 $\delta_x=\epsilon t m_x\le4\epsilon$。在 $A$ 的主块中每枚根的对数模从第一个角变到第二个角都不减。离 $x$ 至多 $\delta_x$ 的每一枚都使对数模至少增加数值常数 $c_1>0$，因为该增量等于
$$
    \frac12\log\left(
         1+\frac{2xy(\cos\delta_x-\cos(2\delta_x))}
               {(x-y)^2+2xy(1-\cos\delta_x)}
                  \right) .
$$
另一主块的贡献也不减。取 $\epsilon$ 充分小，使 (4) 的 $C r\delta_x\le c_1m_x/4$。由 (4)、(5)，对每个这样的 $x$ 必有
$$
                     t^3\lesssim
         \sum_i\frac{(1+y_i)^2 e_i}{(x-y_i)^2+\delta_x^2}.         \tag{6}
$$
只需 (5) 低于固定小门槛时的误差估计，这里不要求其线性控制任意大的对数模。

按半径从大到小贪心选出彼此不交的区间
$I_x=[x-\delta_x,x+\delta_x]$，其三倍覆盖原表。每个三倍区间所含的根数至多 $3m_x$，否则与 $m_x$ 的最大性冲突。对任意 $y\ge0$，在所选区间上求和，有
$$
     \sum_x \frac{m_x(1+y)^2}{(x-y)^2+\delta_x^2}
                                                    \lesssim t^{-2}.
$$
当 $y>6$ 时用不交性给 $\sum m_x\lesssim t^{-1}$ 即可。否则用
$$
    \frac{m_x}{(x-y)^2+\delta_x^2}
        \lesssim \frac1t
                  \int_{I_x}\frac{dz}{(z-y)^2+t^2},
$$
这是由于 $\delta_x=\epsilon t m_x\ge\epsilon t$。现以 $m_x$ 乘 (6) 求和，再用 (3)，得到
$$
       \limsup_n n_t(A)\lesssim
            \limsup_n\, t^{-5}\sum_i e_i\lesssim q\, t^{-4}.
$$
这就证明 (1)。对局部极限上的固定有限支撑窗，直接用根的紧集收敛，或先把计数门槛略微调低再取极限。
