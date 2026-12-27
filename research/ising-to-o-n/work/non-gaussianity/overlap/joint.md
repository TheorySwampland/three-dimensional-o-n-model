# 双臂两个真实终点和二访的联合密度

**研究推导，待复核。** 沿用[分离普通真点](many.md#分离的普通磁腿)的三维零场最近邻单位球面、固定有限整数 $N\ge3$、偶周期磁化率端点与该温度的周期热力学极限。假设 W、$3/2<\rho<2$ 的宽二荷纪录及放大后的直连稀疏。这里保留两处标记和两个真实终点的联合格点位置。末节再由壳平均去掉一个或两个标记。

## 两枚标记

取 $i,j,k,l$ 分别在两两有正距的固定定标紧盒内，$\simeq$ 为对出现的全部格点按 $d\ell=r^{-3}$ 倍计数取积，绝对误差积分趋零。用 $\Pi(k,l)$ 表从 $w$ 到 $k$ 和从 $w'$ 到 $l$ 的两条指定同表臂，未归一，$q$ 为读完的末图。$g=g_r,\ b=b_r$，$m$ 为双臂质量单位。按[三点读数](../frame/tiling.md#三枚真点)记 $A_i,\nu_i$，后者是直连桥按 $T_i$ 取样后的概率，在它之下 $q$ 改指直连桥的末图。令 $G_{ik}=G(y_i-y_k)$。则
$$
 \boxed{\begin{aligned}
 W_{ij}(k,l)&=\frac4{m b^2g}\left[
       \int T^1_{i\to j}\,d\Pi(k,l)+\int T^2_{i\to j}\,d\Pi(l,k)\right]
                                  \simeq 8\alpha^2G_{ij}G_{jk},\\
 D_{ij}(k,l)&=\frac4{m b^2g}\left[
       \int T_i^1 T_j^2\,d\Pi(k,l)+\int T_i^2 T_j^1\,d\Pi(l,k)\right]
                                  \simeq 8\alpha^2G_{ik}G_{jl},\\
 J_{ij}(k,l)&=\frac{1}{2m b^2g}
       \int\langle\bar z_i^2 z_j^2\rangle_q\,[d\Pi(k,l)+d\Pi(l,k)]
                                  \simeq 4\alpha^2G_{ij}^2,\\
 Q_{i,j}(k,l)&=\frac{A_i}{2b g}
       \int\langle\bar z_j^2 z_k z_l\rangle_q\,d\nu_i
                                  \simeq 4\alpha^2G_{jk}G_{jl}.
 \end{aligned}}                                                     \tag{1}
$$
$\alpha=1/2$。前两行按外端走向终点，在通向 $k$ 的臂上读 $i$。第一行还在同一条上依次读 $j$，第二行把 $j$ 放在去 $l$ 的臂上。两端不同仍保留对应的两种分派之和，重合时它们相等。

在[任意数普通真点 (1)](many.md#分离的普通磁腿)取 $n=2,\theta=1,\ H=0$。设两枚普通真点方向为 $e,e'$，写
$$
           u_a=[d_a',e],\qquad v_a=[d_a',e']\qquad (a=0,1,2).
$$
$d_0',d_1',d_2'$ 分别对应两外端、$i,j$，两两内积为一。右侧为
$$
        8\alpha^2(G_{ij}u_0+G_{ik}u_1+G_{jk}u_2)
                   (G_{ij}v_0+G_{il}v_1+G_{jl}v_2).
$$
左侧先删去 $k,l$ 直接互配的项。这时剩余六根腿在三组间两两各有一条连接，故两枚标记同在直连桥上。取绝对值后对 $k,l$ 求和，用共同光滑正大窗支配，所得由[稀疏例外 (4)](pinned.md#转动第二枚标签)趋零。

余下是 $u_a v_b$ 的双线性式，$u,v$ 可各自任取，因为前三色内三个方向线性独立。$u_2v_0$ 的系数给 $W_{ij}(k,l)$，确实接走 $j$ 一根及一枚外腿以后，剩余必按外端、$i,j$ 接合。$u_1v_2$ 给 $D_{ij}(k,l)$。两处真实切口各给两种标号，即两式共同的四。$u_0 v_0$ 给 $2J_{ij}(k,l)$，因为剩余两处自成圈。$u_2 v_2$ 给 $2Q_{i,j}(k,l)$，两枚外腿均经 $i$ 直接相连，余下读 $j$ 的新桥一访。比较各项即得 (1)。

## 在真实终点的壳上消去标记

沿用 (1) 的分离含义，只列仍保留的指标，则
$$
 \boxed{\begin{aligned}
        X_{ik}^{\,l}
        &=\frac{2}{m b g}\left[
           \int T_i^1\,d\Pi(k,l)+\int T_i^2\,d\Pi(l,k)\right]
                                      \simeq 4\alpha G_{ik},\\
        P_i(k,l)&=A_i\int V_q(k,l)/g\,d\nu_i
                                      \simeq 4\alpha G_{kl},\\
        \frac{\langle z_w z_{w'}\bar z_k\bar z_l\rangle}{2m g}
                                      &\simeq 1 .
 \end{aligned}}                                                     \tag{2}
$$
最后一行在任一定标紧区上无需避开 $k=l$，该处按同一个乘积计数。这里已经对两个实际终点同时取绝对值，严格加强[两个终端的乘积检验](grain.md#结论)。

具体取两枚积分为一的非负光滑包络 $\psi,\chi$，支撑分别在 $k,l$ 两盒的小邻域并有正距，且在各自紧盒上有正底。取有限测度
$$
       \mathbb E_r=\frac1{2mg}\iint \psi(y_k)\chi(y_l)
             [d\Pi(k,l)+d\Pi(l,k)]\,d\ell(k)d\ell(l) .
$$
以下以 $k,l$ 作臂名，$L^k_i=T_i^{\text{去 } k}/b$。按[终点壳取等 (6)](grain.md#收回实际终端)，
$$
     Z^k_s=\frac1{\alpha I_s}\int
                   \varphi_s(y_i-y_k)L_i^k\,d\ell(i),
           \qquad I_s=\int\varphi_s G ,
$$
在某列壳上的算术平均 $\overline Z^k_n$ 满足
$\lim_{n\to\infty}\limsup_r\mathbb E_r(\overline Z^k_n-1)^2=0$。去 $l$ 的臂同理，允许各用自己的列。两列壳都取足够小，避开另一支撑和其它要保留的位置。

固定一个 $l$ 的壳，给任意 $|h(i,k,l)|\le1$。用 (1) 的分臂项，
$$
 \begin{aligned}
  \mathbb E_r\int h(i,k,l)L_i^k Z_s^l\,d\ell(i)
   &=\frac1{8\alpha I_s}\int
         h(i,k,l)\psi(y_k)\chi(y_l)\varphi_s(y_j-y_l)
                  D_{ij}(k,l)\,d\ell^{\otimes4}\\
   &=\alpha\int h(i,k,l)\psi(y_k)\chi(y_l)G_{ik}
                                   \,d\ell^{\otimes3}+o(1).
 \end{aligned}                                                      \tag{3}
$$
$i$ 积分限于给定的分离盒。第二行用固定壳与终点之间的正间隙，可作有限个互离小盒的覆盖。误差对 $h$ 一致。用算术平均后，按[双臂高矩](limb.md#结论)的二次界和 Cauchy 去掉壳。无壳的左侧恰是用 $X_{ik}^{\,l}/4$ 作密度。取误差的符号再撤去包络，得到第一行。由[三点相容性的比值 (8)–(9)](../frame/tiling.md#同一处的两个比值)给出第二行。

再令两处标记各取本臂终点的壳，$h=h(k,l)$。同一式给
$$
            \mathbb E_r[h(k,l)Z_t^k Z_s^l]
                 =\iint h(k,l)\psi(y_k)\chi(y_l)\,d\ell(k)d\ell(l)+o(1)
$$
于任意固定 $t,s$。先对两列都取固定项数的算术平均，再用两个二次均值结论和 Cauchy 撤去两个壳，得到 (2) 末行。总端点密度一致有界，由[两团逐点估计](../onset/pin.md#结论)即得，故给定紧区内距对角线至多 $\delta$ 的部分至多 $C\delta^3+o(1)$，可最后撤去间隙。
