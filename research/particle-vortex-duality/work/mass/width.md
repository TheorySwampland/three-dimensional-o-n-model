# 周期一荷能量的两种有限宽度误差

**条件定理，研究推导待复核。** 三维最近邻自由 XY，假设临界标准柱曲率一致有界。取 $\beta_\chi/2\le b<\beta_\chi$，$m=m_{\rm ax}(b)$。令 $E_q(L)$ 为边长 $L$ 的方形周期横截面、时间无穷长的相对真空电荷 $q$ 首能量，$s=Lm$。在充分大的 $s$ 上，有与整数荷、$L,b$ 无关的 $C,p<\infty$ 使
$$
 \boxed{\begin{aligned}
      -C(1+s)^p e^{-2s}
                    &\le L\,[E_1(L)-m]\le C(1+s)^p e^{-s},\\
          L\,[E_q(L)-|q|m]
                    &\ge -C(1+s)^p e^{-2s}\qquad(q\in\mathbb Z).
 \end{aligned}}                                                    \tag{1}
$$
特别地，设 $g_{B_L}$ 为按原格点数归一、减去本周期真空的[化学势增压](../../../ising-to-o-n/work/lee/potential.md#无限柱和横向平铺)，则
$$
        0\le g_{B_L}(u)
                 \le C L^{-3}(1+s)^p e^{-2s}\qquad (|u|\le m).      \tag{2}
$$
此处取边长与真实原格质量的乘积作指数，未将不定号的有限宽度效应直接判为正。证明不用[体化学势给出的另一上界](../thermal/lateral.md)。

## 两个对数差

在横向矩形 $B$ 上将一条边长 $L$ 加倍，另一条边长为 $L$ 或 $2L$，记新截面为 $\widetilde B$。使用[自由时间的三份首值](sheet.md#横截面上的单侧能量序)，写
$$
           \kappa=\log\frac{\lambda^2}{\widetilde\lambda},
              \qquad
           \delta=\log\frac{\widetilde\lambda}
                                   {\lambda\lambda_\pi}.
$$
两者非负。除去 $\delta$ 的全荷上盖，一荷还有相反方向，
$$
       -\kappa\le E_1(\widetilde B)-E_1(B)\le\delta,\qquad
                  E_q(\widetilde B)-E_q(B)\le\delta .                \tag{3}
$$
确实对一对外腿，[有源配对恒等式 (4)](cover.md#任意符号的双盖)中的无奇圈概率至多一，故未归一投影二点还上界于 $Z^2 G(x,y)$。将外源置于自由时间两端，按[全荷比较 (2)](sheet.md#横截面上的单侧能量序)取 $T$ 次根。盖中固定一张的正端和两张求和的负端与首态重叠都严格正，因为无扭角的层 Fourier 矩阵在固定总荷上严格正。于是
$\widetilde\lambda e^{-E_1(\widetilde B)}
   \le \lambda^2 e^{-E_1(B)}$，得左边。对多荷时有额外配对，不能以概率至多一作同样的推断。

## 固定形状热迹

这里横截面 $C$ 的两边都是 $L,2L,4L,8L$ 中的任意数，时间长度记为 $u$。设 $\lambda_C$ 是无扭角最大本征值，$Z_C(u)$ 是时间也周期的配分。先证明
$$
             T_C(u)=Z_C(u)/\lambda_C^u-1
                      \le C_1(1+s)^{p_1}e^{-mu}
                          \qquad(L\le u\le 8L).                    \tag{4}
$$
最高本征值以下的相对能量均至少 $E_1(C)$。非零荷由[整数荷凸性](../../../ising-to-o-n/work/lee/spectrum.md#傅里叶系数与凸性)，中性去真空由[跨组配对](../../../ising-to-o-n/work/os/cluster.md)在无限时间、此固定周期横截面上给出至少 $2E_1(C)$。具体一层的整体反号偶多项式去均值后在两截面间有至少两条跨线，固定截面二点每条至多 $C_C e^{-E_1(C)t}$。偶多项式在中性层空间稠密，常数允许依赖截面，因为只读谱底。

已有
$$
          E_1(C)\ge m-C L^{-1}e^{-c s},\qquad
          E_1(C)\le m+C L^{-1}\log(2+s).                            \tag{5}
$$
下界先按[真空角代价 (6)](cover.md#真空角代价)依次将较短边加倍至正方形，再用同页方形的下侧估计。只用这份下界，无需事先有方形的上侧指数精度。上界将边长与 $L$ 同阶的自由横截面嵌入，按[有限横宽一荷比较 (1)](../thermal/strip.md)及 Ginibre 即得。

选 $v=\lceil A m^{-1}\log(2+s)\rceil$，$A$ 是充分大的固定常数。令 $s$ 再充分大，故 $v\le L/2$ 且 $v$ 充分大。由正转移幂迹沿每一方向的压强单调性及[立方周期的真空指数误差](../thermal/screen.md#用小环面上盖大环面)，
$$
   \log(1+T_C(v))
       \le v|C|[P_{v,v,v}(b,0)-P_\infty(b,0)]
       \le C_2(L/v)^2 e^{-c m v}\le C_3 .
$$
第一步中无穷时间、固定周期截面的每格点压强至少为体压强，可将另两条周期逐次趋于无穷。立方误差只需沿二幂倍增体积求和，初始整数边长任意且充分大。故去真空热迹在 $v$ 处有一致上界。再用 (5)，
$$
         T_C(u)\le e^{-(u-v)E_1(C)}T_C(v)
               \le C_4(2+s)^{p_1}e^{-mu},
$$
证得 (4)。先取对数长度是为了在保留目标指数的同时只付固定多项式。

## 交换转移方向后的一阶相消

取 $T=4L$。写
$$
       Z(t)=Z_B(t),\quad
       \widetilde Z(t)=Z_{\widetilde B}(t),\quad
       Z_\pi(t)=\operatorname{Tr}K_{B,\pi}^t,\qquad
       D(t)=\log\frac{\widetilde Z(t)}{Z(t) Z_\pi(t)}\ge0 .
$$
非负性是[零外腿的双盖式 (1)](sheet.md#任意多的外腿)。对 $t=T,2T$，交换时间与要加倍的横向周期。得到新横截面 $C$，其两边是原另一横向周期与 $t$。沿新时间取首值归一。将非真空态本征值比的 $L$ 次幂列为 $r_j$，令 $a$ 为其中奇荷之和，$b'$ 为剩余之和。实 $\pi$ 扭角正好按电荷奇偶取迹。于是
$$
 \begin{aligned}
  D(t)&=\log\frac{1+\sum_j r_j^2}{(1+b')^2-a^2}
                      \le C\, T_C(L)^2,\\
  D_0(t)&=\log\frac{Z(t)^2}{\widetilde Z(t)}
        =\log\frac{(1+T_C(L))^2}{1+\sum_j r_j^2}\le 2 T_C(L).
 \end{aligned}                                                      \tag{6}
$$
首式因 $a+b'=T_C(L)$ 已小，分母至少 $1-a^2$，故只需二阶。这里只在相邻两个固定形状的时间长度使用横向迹。

回到原时间，令 $H(t)=\log(1+T_B(t))$，$\widetilde H,H_\pi$ 类似，各自减去相应首值。三者都不增且非负，实扭转也因核沿原时间正而有此性质。由
$$
   D(t)=t\delta+\widetilde H(t)-H(t)-H_\pi(t),\qquad
   D_0(t)=t\kappa+2H(t)-\widetilde H(t),
$$
得到
$$
 \begin{aligned}
      T\delta &\le D(2T)-D(T)+\widetilde H(T)
                            \le D(2T)+\widetilde H(T),\\
      T\kappa &\le D_0(T)+\widetilde H(T).
 \end{aligned}
$$
带扭转的余迹已由单调性消去，不需对它另证能隙。按 (4)、(6)，
$$
        L\delta\le C(1+s)^p e^{-2s},\qquad
        L\kappa\le C(1+s)^p e^{-s}.                                \tag{7}
$$

最后用 (3) 沿两个横向交替加倍并求和。对一荷，极限为 $m$，得到 (1) 首行。对任意固定整荷 $q$，加倍后的能量至少 $|q|$ 乘同截面一荷能量，故下极限至少 $|q|m$。把 (7) 中与 $q$ 无关的误差和移回起始截面即得 (1) 第二行。沿[有限横截面的精确 Legendre 式](../../../ising-to-o-n/work/lee/potential.md#无限柱和横向平铺)取上确界便得 (2)。使用全荷共同误差，故在 $|u|=m$ 也有效。
