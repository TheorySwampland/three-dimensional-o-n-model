# 保留筛选的反射平方可以只付可和的余项

**研究推导，待复核。** 采用[带筛选的任意固定阶递推](iterate.md#结论)的三维最近邻零场球面铁磁，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态。先送热力学极限。内盒及邻点支于 $Q_a$，$a\ge1$，$P,Q$ 为任意盒内概率，$E$ 是净二荷盒缝的事件。记 $F_E=L_{\mathbf1_E}z_Pz_Q$，
$$
       X_t(E)=\int_E A(P,Q)B(v_t,v_t)\,d\omega .
$$
$v_t$ 为[普通的正壳](prefix.md)，因此 $X_t(E)\lesssim1$。

## 结论

对二进 $s\ge1$，用[半球比较](half.md#径向窗与比较式)的
$\eta_s^*=e_s+\sqrt{d_s^*}+s^{-1}$，其中 $d_s^*$ 是[覆盖远壳的四阶亏损](moment.md#一个覆盖远壳的可和列)。记 $\gamma=1/4$，对实 $t\ge1$ 置
$$
          r_t=(a/t)^\gamma+
                      \sum_s 2^{-\gamma|\log_2(s/t)|}(\eta_s^*)^2 .
$$
因此 $\sum_{t\ge a,\ t\ {\rm 二进}}r_t\lesssim1$，且 $r_t/r_u\le2^{\gamma|\log_2(t/u)|}$。按所需固定几何常数放宽 $e_s$ 的间隙常数即可。

取 $m\ge0$ 固定。令 $Z_1,\ldots,Z_m$ 是平面普通磁窗，每枚为 $z$ 或 $\bar z$，高度至多 $Ct^{-5/2}$，支于 $ct\le |x|\le Ct$。取一张距原点与 $t$ 可比的坐标镜面 $\Theta$，所有窗和内盒在同侧，距面至少 $c't$。则对充分大固定比例 $t/a$ 及二进 $t$ 有
$$
       \boxed{\qquad
         \left\|t F_E\prod_{j=1}^m Z_j\right\|_\Theta^2
                                      \lesssim X_t(E)+r_t .
              \qquad}                                               \tag{1}
$$
常数可依赖 $m$ 及固定几何。允许把事件指示换成绝对值逐份至多为该指示的实筛选。特别对固定 $b_0\ge256$、$s\ge t$ 二进，在 $H_t=v_{t/b_0}$ 的规范下，
$$
   \boxed{\qquad
       \int_E A(P,Q)|B(H_t,v_s-v_t)|\,d\omega
              \lesssim
              \sqrt{\mathcal E(t,s)}\sqrt{X_t(E)+r_t}.
            \qquad}                                                 \tag{2}
$$
这里 $b_0$ 取固定二的幂。由[净二荷一枚反端的通量](../arrival/weight.md#读出盒缝的局部函数)在 $m=1$ 取负腿 $\bar z_{H_t}/\sqrt t$，以差的符号乘事件指示即得 (2)。与[有限次归纳](iterate.md)相比，本页没有任意小的幂次损失。

## 以待估的所有阶数作归一

使用[半球比较](half.md)的 $W_{j,t}$ 和 $M_{k,j}(t)$，$j\ge0$ 取整数，$k\ge2$ 取偶数。其径向母窗在 $|x|\le1$ 为零，在 $1.01\le|x|\le 8+4j$ 为 $e^{-\lambda|x|}$，$\lambda=10^{-3}$，外缘一单位内光滑截断。取充分大固定 $C_0$，以下 $t$ 可取一切实数 $t\ge C_0 a$。指定一个二进 $T\ge C_0 a$，令
$$
        Y(t)=2^{\gamma|\log_2(t/T)|}
                         \big[X_{2T}(E)+r_T\big],\qquad \alpha=3/4.
$$
于是 $r_t\le Y(t)$。取两个待定常数 $B_0,L_0$，$L_0$ 大于一，置
$$
      H_j=\exp((2+j)^{B_0}),\qquad
      \mathcal B=\sup_{j,k,t}
             \frac{M_{k,j}(t)}
                {H_j L_0^k(k!)^\alpha Y(t)} .
                                                                    \tag{3}
$$
固定 $T,a$ 后 $\mathcal B<\infty$，因为 $M_{k,j}(t)\le C^k\sqrt{k!}$ 及 $Y(t)\ge r_T>0$。我们将得到 $\mathcal B\lesssim1$，常数不依赖 $T,a$ 或事件。下文中 $C$ 为可逐次增大的固定常数，选择 $B_0$ 前所用的 $C$ 不依赖 $B_0$。阶数权 $(k!)^\alpha$ 介于普通磁矩增长和一次阶乘之间，两端都留有余量。

## 一枚微分腿

写 $\partial=t\,d/dt$。由归一，$\partial W_{j,t}=-W_{j,t}/2+D_{j,t}$，其中
$$
       D_{j,t}(x)=t^{-5/2}
                  \big[-2f_j(r)-r f_j'(r)\big],\qquad r=|x|/t .
$$
括号内为一个径向母窗，牛顿势在 $r\le1$ 时为零。确实设 $P_j$ 为 $f_j$ 的牛顿势，括号内的势就是 $-r P_j'(r)$。由于所有 $f_j$ 和所需有限阶导数有共同的指数衰减，势在 $r\asymp R\ge1$ 的环带上的固定阶缩放导数一致为 $O(1/R)$。也可用径向公式
$-rP_j'(r)=r^{-1}\int_0^r v^2 f_j(v)\,dv$ 直接核对。

令 $Z_0$ 用 $D_{j,t}$，其余 $k-1$ 枚 $Z_i$ 用 $W_{j,t}$，所有外腿净荷为负二。只扣掉第一腿的内部收缩，记
$$
         \mathcal P(Z_0;Z_1,\ldots,Z_{k-1})=
             Z_0\prod_i Z_i-\sum_l\langle Z_0 Z_l\rangle\prod_{i\ne l}Z_i .
$$
我们先证明
$$
 \boxed{\quad
    t\left|\langle F_E\mathcal P(Z_0;Z_1,\ldots,Z_{k-1})\rangle\right|
       \le e^{C(2+j)^C}\,
               L_0^k(k!)^\alpha
                      (1+\sqrt{H_{j+1}\mathcal B})\,Y(t) .
       \quad}                                                       \tag{4}
$$
在 $k=2$ 时还可将 $D_{j,t}$ 换成两枚 $t^{-5/2}$ 级径向母窗之差，只须两者在内球的牛顿势相同、在 $|x|\le1$ 内无支撑，且母窗及固定阶导数具备共同的指数衰减。此时唯一的普通窗可以是被 $C W_{j,t}$ 覆盖的任意非负窗。

先把 $Z_0$ 的势分到六个方向，要求每片在 $a'\cdot x>0.56|x|$，$a'$ 为带号坐标单位向量。再分成各个 $s$ 级环带，$s$ 从不超过 $t$ 的最大二进半径起。先分势再作格点 Laplace，得到每壳固定数目的
$$
            O(\sqrt{t/s})\,Z_s^\circ,\qquad
                     Z_s^\circ\text{ 的权是 }s^{-1/2}L[\phi_s(\cdot/s)] .
$$
母窗支在固定紧环带，具一致光滑界。各片的支撑包括其势都可要求
$a'\cdot x\ge0.55 t$ 及 $a'\cdot x\ge c s$，留出一格影响。连续和格点 Laplace 的差在该壳每点至多 $C\sqrt t\,s^{-5}$，如[四腿余尾](outer.md#外部余尾)。用删掉筛选后的逐行上界，这些差总共只给 $C^k\sqrt{k!}\,t^{-2}$，因为每枚差腿与各普通腿及 $\sqrt t$ 倍内根的绝对二点费用至多 $C\sqrt{t/s}\,s^{-2}$。若差腿为负荷则将所有荷共轭后按行估计。若 $t\le C_1 k$，用 $D_{j,t}$ 本身的体积窗界直接得 (4)，因 $Y(t)\ge t^{-\gamma}\ge(C_1k)^{-\gamma}$，余下的 $k^\gamma$ 可由阶乘余量吸收。以下取 $C_1$ 充分大使[半球比较](half.md#径向窗与比较式)在 $b=k$ 时适用。

## 按外侧腿数选切口

逐个方向片旋转到 $a'=e_1$。在 $[0.52t,0.54t]$ 间取 $k$ 张坐标半整面，面距相隔至少 $4h$，$h=t/(10^4 k)$。给每枚普通腿指定一个位置时，至少有一张面在两侧距离 $h$ 内没有普通位置。取最靠外的这种面。按选中的面 $d$ 和处于右侧的普通标签集合分拆，记这组标签数为 $l$，左侧数 $m=k-1-l$。左侧全部使用
$U=W_{j,t}\mathbf1_{\{x_1\le d-h\}}$。右侧标签均有 $x_1\ge d+h$，而所有更外的候选面在距离 $h$ 内各有一枚右侧标签。后一组条件至多有 $l$ 条，各条带互离。对未被占用的条带作容斥，得到至多 $2^l$ 项，每项只令每枚右侧窗在指定的条带外取权。不对 $m$ 条左腿另付分拆代价。端点相等时采用一致的半开区间规则即可。

此分拆对 $\mathcal P$ 也成立，因其关于各位置权多线性，先按所有指定位置分拆，再对各腿单独求和。在每项中，若只扣除第一腿与右侧的内部收缩，右侧的反射范数至多
$$
        (C R_j^C)^{l+1}\sqrt{l!}
                        \left(\eta_t^*+ e_s+\sqrt{d_s^*}\right).
                                                                    \tag{5}
$$
若 $s\le C_2 R_j t$，按[指定腿反射 (4)](moment.md#只扣掉一枚指定腿的收缩)。体积窗相对 $\Phi_{t_0}$ 的高度损失至多 $C R_j^C$，$t_0$ 为 $t$ 下方最近的二进半径；镜像也有同一上界。第一腿和镜面的间隙始终至少为 $c' s$，它的反射范数至多 $C e_s$。若 $s>C_2R_j t$，用[整层暂存总质量 (1)](slice.md#结论)，取 $C_2$ 满足其几何要求。容斥后的窗仍满足该文所有高度及支撑要求。两种情况下，若第一腿与左侧的一枚收缩，二点至多 $C e_s$，其余 $l$ 枚右腿反射范数至多 $C^{l+1}\sqrt{l!}$。所以 (5) 仍足够，只是左侧少一枚标签。

关于左侧 $m$ 枚普通腿，令 $p,q$ 为各荷色的枚数。因 $|p-q|\le l+3$，[截面二项式 (1)](half.md#径向窗与比较式)给
$$
 \begin{aligned}
   \left\|t F_E z_U^p\bar z_U^q\right\|_{\Theta_d}
      \le C k^C
        C^l 2^{-m}e^{2\lambda m}
              \sqrt{H_{j+1}\mathcal B\, Y(t)}
                    L_0^{m+1}((2m+2)!)^{\alpha/2}.
 \end{aligned}                                                       \tag{6}
$$
左侧少一枚时可将式中 $m$ 仍取原值，代价是固定倍数。没有这种项时无需处理 $m=0$ 的减一。

## 阶乘的比较

对 (5)、(6) 作反射 Cauchy，数量至多为
$C k^2\, 2^l\binom{k-1}l$，包括面、容斥及第一腿与一枚左腿收缩的选择。按 $s$ 级的系数相加时，
$$
          \sum_{s\ge t_0}\sqrt{t/s}
                    \left(\eta_t^*+e_s+\sqrt{d_s^*}\right)
                      \lesssim\sqrt{r_t}\le\sqrt{Y(t)} .
$$
故只需核对各个 $l$ 的阶数常数。

对 (6) 用 $((2m+2)!)^{1/2}\le 2^{m+1}(m+1)!$。除以 $L_0^k(k!)^\alpha$ 并去掉 $\sqrt{H_{j+1}\mathcal B}Y(t)$ 后，费用至多
$$
      C k^C\,\tau^m
         (C R_j^C)^{l+1}
         \frac{\binom{k}{l}^{1-\alpha}}{(l!)^{\alpha-1/2}},
                       \qquad \tau=e^{2\lambda}2^{\alpha-1}<1 .
$$
固定一个充分小的 $v>0$，用 $\binom k l\le (1+v)^k v^{-l}$ 使 $\tau(1+v)^{1-\alpha}<1$。余下对 $l$ 的和至多 $\exp(C R_j^C)$，例如用 $\alpha-1/2=1/4$ 和 Hölder。若没有 $2^{-m}$，就不能按这个办法控制 $l=0$ 的项。

这证明了 (4)。

## 二阶起点

将 $M_{2,0}(T)$ 的两枚腿先后换成 $v_{2T}/\sqrt T$ 的固定正倍数，选此倍数使两枚母窗的中心牛顿势相同。该壳被 $C W_{0,T}$ 覆盖，因为支撑在半径 $2T$ 附近，且在 $T$ 内无支撑。按 (4) 的变形，两个反端同号，不扣内部配对。故
$$
         M_{2,0}(T)\lesssim
             X_{2T}(E)+C_{B_0,L_0}(1+\sqrt{\mathcal B})Y(T).
$$
同样把任意 $M_{2,j}(t)$ 的两枚腿分别换成 $W_{0,t}$ 的固定倍数，倍数在上下一致正界之间。只选 $k=2$，所用窗均由 $C W_{j,t}$ 覆盖。代入 (4) 得
$$
       M_{2,j}(t)\lesssim M_{2,0}(t)+
                 e^{C(2+j)^C} L_0^2 (1+\sqrt{H_{j+1}\mathcal B})Y(t).
$$
最后 $|\partial M_{2,0}(t)|$ 仅有两次微分腿项，因 $\partial$ 作用于前面的 $t$ 恰好消去两枚 $-W_{0,t}/2$，而两枚同号无收缩。故从 $T$ 向两侧积分，使用 $\int_{\min(T,t)}^{\max(T,t)}Y(s)\,ds/s\le Y(t)/\gamma$，有
$$
                 M_{2,0}(t)\le C_{B_0,L_0}(1+\sqrt{\mathcal B})Y(t).
$$

## 所有高阶一起吸收

对偶数 $k\ge4$ 逐腿微分。$k$ 枚 $-W_{j,t}/2$ 与前面的 $t$ 给出左侧阻尼项。把 $\mathcal P$ 所扣的收缩恢复，每个二点一致有界，且每次恰删去相反荷的一对。用 (4) 得
$$
 \begin{aligned}
     \partial M_{k,j}(t)+(k/2-1) M_{k,j}(t)
        \le C k^2 M_{k-2,j}(t)
          + e^{C(2+j)^C}L_0^k(k!)^\alpha
                        (1+\sqrt{H_{j+1}\mathcal B})Y(t) .
 \end{aligned}                                                       \tag{7}
$$
在 $C_0 a$ 处由删掉筛选后的普通磁矩界，除以 (3) 的规范至多常数，因为 $Y(C_0 a)\ge C_0^{-\gamma}$。从这里积分，$Y(s)\le (t/s)^\gamma Y(t)$，阻尼核的积分至多 $1/(k/2-1-\gamma)\le C/k$。故第一项在除以 (3) 规范后至多
$$
                 C L_0^{-2} k^{1-2\alpha}\mathcal B .
$$
先把 $L_0$ 固定得足够大，使此项至多 $\mathcal B/2$。再固定 $B_0$ 足够大，使
$$
              \sup_{j\ge0}
                 e^{C(2+j)^C}\frac{1+\sqrt{H_{j+1}}}{H_j}<\infty .
$$
确实 $(j+3)^{B_0}/(j+2)^{B_0}\to1$，这里只需对充分大的 $j$ 吸收，其余是有限个固定常数。连同二阶起点可得
$$
            \mathcal B\le C_{B_0,L_0}(1+\sqrt{\mathcal B})
                                  +\mathcal B/2 .
$$
因而 $\mathcal B$ 有与 $T$、内盒及事件无关的上界。

## 回到原来的窗

对 (1) 的固定几何和阶数，先用[保留原筛选的镜侧平滑 (1)](../arrival/exact.md#结论)，得到 $2m+2$ 枚离开内盒固定比例距离的非负体积窗。取 $T=t/2$，在 (3) 中把新读数的尺度选为 $t'=c_1 t$，$c_1$ 是足够小的固定正数，使所有这些窗都支在 $1.01t'$ 以外。再取固定 $j$ 足够大使所有窗均被 $W_{j,t'}$ 的常数倍覆盖。按非负性，待估读数至多 $C M_{2m+2,j}(t')$，它已由 $C Y(t')\lesssim X_t(E)+r_t$ 控制。调整 $t/a$ 的固定下界使 $t',T\ge C_0 a$，得到 (1)。

## 对全部有界筛选同时选小的余权

记 $d\pi=A(P,Q)\,d\omega$，$x_t=B(v_t,v_t)$，故 $X_t(E)=\int_E x_t\,d\pi$。对每个固定的几何和 $m$ 存在一份 $\rho_t\ge0$，$\int\rho_t\,d\pi\lesssim r_t$，使任意有界实筛选 $g$ 都有
$$
      \left\|t L_g z_Pz_Q\prod_{j=1}^m Z_j\right\|_\Theta^2
                      \lesssim\int g^2(x_t+\rho_t)\,d\pi .           \tag{8}
$$
这里筛选只用净二荷记录。事实上上一步的 $M_{2m+2,j}(t')$ 对事件 $E$ 是一份正测度，可写成 $\int_E K_t\,d\pi$。所有事件都有
$\int_E K_t\,d\pi\le C(X_t(E)+r_t)$，故 $\rho_t=(K_t-Cx_t)_+$ 的积分至多 $C r_t$。对 $g$ 在同一镜侧平滑里保留 $g^2$，便得 (8)。同一组固定几何下各窗都能由同一径向窗覆盖，因而无需按筛选或普通窗口另选 $\rho_t$。

尤其对 (2) 的 $H_t$，可以对六个方向共用一份余权，使所有二进 $s\ge t$ 同时有
$$
        \int\frac{B(H_t,v_s-v_t)^2}{x_t+\rho_t}\,d\pi
                                       \lesssim\mathcal E(t,s).     \tag{9}
$$
如[盒缝上的对偶](../arrival/weight.md#读出盒缝的局部函数)，先用 (8) 控制任意有界实 $g$ 的通量，再取加权二次型的对偶。特别 $\sum_{t\ge C_0a}\int\rho_t\,d\pi\lesssim1$。没有从 (9) 逐记录删去分母中的 $\rho_t$。
