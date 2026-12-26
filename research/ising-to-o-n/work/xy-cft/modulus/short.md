# 一对有限参数的模共轭比较

**条件定理，研究推导待复核。** 三维零场自由 XY 于 $\beta_\chi$ 取 [W](../normalization.md)。在[外楔交质量重数空间](../weakform/outward.md)记
$$
   d=\Delta-\tfrac12\in(0,\tfrac14),\qquad H=\mathsf M^2/4,\quad
   Q=R^2,\quad E=\operatorname{Dom}\sqrt H,\quad L=i[Q,H].
$$
采用[一次半径与磁高斯](perturbation.md#半径误差的能量范数)的 $J,H_1,Q_1=R_1^2,g_t,v_t=Jg_t$，内积第二槽线性。令
$$
   g=g_1,\quad v=v_1,\quad \|v\|=1,\quad
   \delta=Q_1[g]-Q[v]\ge0,\qquad a_0=H[v]-\Im L(Hv,v).
$$
由[磁高斯的曲率恒等式](tangent.md#一阶曲率的精确缺口)，$a_0\ge(1-d)\delta/2$。本页只用该恒等式，无需其中关于角群的附加条件。

## 结论

记 $\tau_s=1-e^{-s}$，$b,s>0$，[正向高斯热步](../weakform/outward.md#端点与实时间积分)为
$$
              F_b(s)=e^{Q/(be^s)}e^{-b(e^s-1)H}e^{-Q/b}.
$$
有只依赖于 $d$ 的常数 $C_d<\infty$，使 $(1+b)s\le1$ 时
$$
  \boxed{\qquad
    \frac{(1+b\tau_s)^{-d}-\|F_b(s)v\|^2}{2b}
          \ \ge\ s^2\big(a_0-C_d\delta(1+b)s\big).
         \qquad}                                                   \tag{1}
$$
因此取 $\epsilon_d>0$ 使 $\epsilon_d\le1$ 且 $C_d\epsilon_d\le (1-d)/4$。对 $(1+b)s\le\epsilon_d$，(1) 右边至少为 $(1-d)\delta s^2/4$。

按[点磁制备的模共轭读数](../weakform/probe.md#点磁制备的精确系数)，取 $\xi=\phi(1,-1,0)\Omega$，$A_b=e^{-ibP_u}e^{-iP_{y^2}/b}$，$J_b$ 为 $A_b$ 共轭右楔后的模共轭。只用分开配对的涂抹极限。则
$$
  \rho_b(s)=\frac{\langle A_b\xi,J_{be^s}A_b\xi\rangle}
                 {\langle A_b\xi,J_bA_b\xi\rangle}
           =(1+b\tau_s)^{-1/2}\|F_b(s)v\|^2 .
$$
在上述短区间得
$$
    (1+b\tau_s)^{-\Delta}-\rho_b(s)
        \ \ge\ \frac{1-d}{2\sqrt{1+b\tau_s}}\,b s^2\delta .        \tag{2}
$$
以下任一条件足以推出全阶磁共形。

* 在**一对**满足 $(1+b)s\le\epsilon_d$ 的正参数上，有 $\rho_b(s)\ge(1+b\tau_s)^{-\Delta}$。
* 沿任一列 $(1+b)s\to0$，有
$$
         \liminf\frac{(1+b\tau_s)^{-\Delta}-\rho_b(s)}{b s^2}\le0 .
$$

这是因为 $\delta=0$ 即由[高斯取等](../copy/oscillator.md#高斯向量和半径误差)给出共形。若 $\delta=0$，证明中的误差式也直接给出 $\rho_b(s)=(1+b\tau_s)^{-\Delta}$。单个有限参数判据不需控制长时间、取 $b$ 的边界值或先赋予 $L$ 自伴实现。未从 W 给出真实模共轭读数的所需下界。

## 一次高斯测试上的误差

令 $L_1=i[Q_1,H_1]$，在一次半径 $r$ 的 $r^{2d-1}dr$ 坐标，$iL_1=-(r\partial_r+d)$。以下 $w$ 限于有界次多项式乘 $g_a=c_d a^{-d}\exp(-r^2/a)$，多项式的变量为 $r^2$，系数一致有界，温度 $a$ 在正半轴固定紧区间。固定次数和这些上盖后，常数可只依赖 $d$。写
$$
 T(w)=JQ_1w-QJw,\quad
 \mathcal E_j(w,h)=\langle R_1^jw,R_1^jh\rangle-
                                \langle R^jJw,R^jJh\rangle .
$$
由[半径误差的估计 (5)–(7)](perturbation.md#半径误差的能量范数)及伸缩，
$$
    \mathcal E_j[w]\le C_d\delta\quad(j=1,2),\qquad
    \|T(w)\|+\sqrt{H[T(w)]}\le C_d\sqrt\delta .                     \tag{3}
$$
具体地，把 (7) 的高斯换为 $w$，同一切开式给
$$
 \begin{aligned}
 \|T(w)\|^2&\le 2\Re\mathcal E_1(Q_1w,w),\\
 H[T(w)]&=-\Re\mathcal E_2(H_1w,w)-\mathcal E_1[w]
                                  +2\Re\mathcal E_1(H_1Q_1w,w).
 \end{aligned}
$$
右边全由 (5) 及 Cauchy 控制。温度微分或施以 $H_1$ 只增大固定次数。

对 $\eta\in E$ 置
$$
 \begin{aligned}
   \mathfrak B(w,\eta)
      &=iL(Jw,\eta)-\langle -iJL_1w,\eta\rangle\\
      &=H(T(w),\eta)-\langle T(H_1w),\eta\rangle .
 \end{aligned}                                                      \tag{4}
$$
第一行的 $iL$ 在此按 $-H(QJw,\eta)+\langle QHJw,\eta\rangle$ 读，因 $QJw\in E$ 且 $HJw=JH_1 w$ 有全部半径矩。对有界半径支撑的 $\eta$，这正是原来的局部形式，可先截断 $Jw$ 再用形式局域性。由 (3)，
$$
 \begin{aligned}
       |\mathfrak B(w,\eta)|&\le C_d\sqrt\delta
                                \big(\sqrt{H[\eta]}+\|\eta\|\big),\\
       \mathfrak B(w,Jh)&=\mathcal E_1(w,H_1h)-\mathcal E_1(H_1w,h),
                       &|\mathfrak B(w,Jh)|&\le C_d\delta .
 \end{aligned}                                                      \tag{5}
$$
第二行中 $h$ 也属同样的测试族，温度和系数的各一阶导数仍有此界。尤其
$$
                  \Re\mathfrak B(H_1g,v)=a_0                       \tag{6}
$$
正是[曲率恒等式的两个半径之差](tangent.md#一阶曲率的精确缺口)。

记 $z_t=F_b(t)v$。按[热步的弱方程及配对](../weakform/outward.md#流动截断的配对)，$z_t$ 在原空间连续且属于局部时间 $L^2(E)$，
$$
 \begin{aligned}
       \partial_t\langle Jw,z_t\rangle
             &=\langle -iJL_1w,z_t\rangle+\mathfrak B(w,z_t)
                                      -be^t H(Jw,z_t),\\
       \|z_t\|^2&=1-2b\int_0^t e^u H[z_u]du .
 \end{aligned}                                                      \tag{7}
$$
第一行先在 $\chi_N Jw$ 上用原方程，$\chi_N=\chi(R/N)$，$\chi$ 光滑紧支且在 $[0,1]$ 恒一。将 $\chi_N$ 从 $L$ 第一槽移至第二槽所多出的是 $\langle Jw,R(\partial_R\chi_N)z_t\rangle$，由混合二次项得到，随 $N\to\infty$ 一致趋零。用 $\chi_N z\to z$ 在局部时间 $L^2(E)$ 的收敛及 (4) 即得第一行，无需假设 $z_t$ 有二次半径矩。参数光滑随时间变动的 $w$ 也可用 (7)，左边求导时右边加上 $\langle Jw',z_t\rangle$。这可在同一截断上先用弱导数乘法法则。

## 参照轨道与耗散

设 $S_t$ 是物理伸缩，$S_t^*HS_t=e^{-2t}H$。置
$$
   Y_t=S_t e^{-b\tau_t H}v=e^{dt} v_{e^{2t}(1+b\tau_t)},\qquad
   x_t=z_t-Y_t .
$$
在 $J$ 的像中令 $A=J(iL_1)J^*$ 表示伸缩生成元，以下只用于上述光滑测试。于是
$$
    Y_t'= A Y_t-be^t H Y_t,\quad
    \|Y_t\|^2=(1+b\tau_t)^{-d}
            =1-2b\int_0^t e^u H[Y_u]du .
$$
由 (7) 展开 $\|x_t\|^2$，用 $\Re\mathfrak B(J^*Y_u,Y_u)=0$ 得
$$
    \tfrac12\|x_t\|^2+b\int_0^t e^u H[x_u]du
        =-\int_0^t\Re\mathfrak B(J^*Y_u,x_u)du .                   \tag{8}
$$
若 $\delta=0$，(3)–(5) 于每个有限参数段都适用，(8) 直接给 $x_t=0$。

下设 $(1+b)s\le1$，记
$$
       M=\sup_{0\le t\le s}\|x_t\|,\qquad I_s=\int_0^s e^u H[x_u]du .
$$
由 (5)、(8) 及 Cauchy，
$$
    M^2\le C_d\sqrt\delta\big(\sqrt{sI_s}+sM\big),\qquad
    M\le C_d\big(\delta^{1/4}(s I_s)^{1/4}+s\sqrt\delta\big).       \tag{9}
$$
特别未将能量积分除以 $b$ 来估计。

## 倒推一次测试

对 $0\le u\le t\le s$ 在一次空间的像上置
$$
 P(t,u)=S_{t-u}\exp\!\big(-b e^u\tau_{t-u}H\big),\qquad
 W(u,t)=P(t,u)^* H Y_t .
$$
由伸缩公式，$\partial_t P=(A-be^t H)P$，且 $P(t,u)P(u,r)=P(t,r)$。因此 $\partial_u W=(A+be^uH)W$，末值为 $HY_t$。这两条轨道 $W(u,t)$、$Y_u$ 都是 $J$ 作用在 (3) 的测试上。具体地，伸缩把 $g_a$ 送至 $e^{dh}g_{e^{2h}a}$，$h$ 为伸缩参数；热步把 $g_a$ 送至相应增加温度的高斯。对 $H_1g_a$ 用温度微分即得同样的表示。故参数在只依赖 $d$ 的固定紧集，温度有正下界，与 $H v,v$ 相应参数之差为 $O_d((1+b)s)$。

把 $W(u,t)$ 放在 (7) 第一槽，同时减去 $Y_u$ 的方程。参照生成元与热项均相消，因 $x_0=0$ 得
$$
 \begin{aligned}
    \Re\langle H Y_t,x_t\rangle
       &=\int_0^t\Re\mathfrak B(J^*W(u,t),z_u)du\\
       &=a_0t+O_d(\delta(1+b)st)
           +O_d\left(\sqrt\delta\int_0^t
                            \big(\sqrt{H[x_u]}+\|x_u\|\big)du\right).
 \end{aligned}                                                      \tag{10}
$$
第二行在 $z_u=Y_u+x_u$ 的第一项用 (5) 的双高斯估计及 (6)，第二项用单槽估计。

最后两份范数亏损相减得
$$
    \frac{\|Y_s\|^2-\|z_s\|^2}{2b}
         =I_s+2\int_0^s e^t\Re\langle H Y_t,x_t\rangle dt .
$$
(10) 的主项至少为 $a_0 s^2$。最后一项所生误差由 (9) 至多为
$$
 \begin{aligned}
   C_d\sqrt\delta\,s\big(\sqrt{s I_s}+sM\big)
      &\le C_d\big(\sqrt\delta\,s^{3/2}\sqrt{I_s}
              +\delta^{3/4}s^{9/4} I_s^{1/4}+\delta s^3\big)\\
      &\le I_s/2+C'_d\delta s^3 .
 \end{aligned}
$$
第二项所生误差至多为 $C_d\delta(1+b)s^3$。保留 $I_s$ 的非负余量即得 (1)。
