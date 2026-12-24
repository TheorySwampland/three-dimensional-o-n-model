# 任意多项式的三腿及高阶远反射

**研究推导，待复核。** 用[二元行列式](pencil.md#三阶型与目标)的三维最近邻、固定有限 $N\ge2$、周期磁化率端点 $\beta_*$、$p,\delta,u,D$ 及 $h_D$。具体地，$p$ 为非负概率，$p,\delta$ 支在 $Q_u$，$\|\delta\|_1\le C_0u$，$V(p,|\delta|)\le C_0$，$D\ge C_1u$，$C_1$ 固定足够大。$\Theta$ 是距原点 $D/2$ 的任一坐标整面反射加复共轭。先取热力学极限。没有 W 或振幅下界。

## 带一枚多余正荷的级数

令
$$
 \begin{aligned}
   \mathcal L_p(w)&=\log\langle e^{z_p+\bar z_w}\rangle,\qquad
         S_p=-\mathrm d^2\mathcal L_p(0),\\
   Y_m&=[t^m]\,
       \frac{\displaystyle\sum_{k\ge0}
                  z_p^{k+1}\bar z_\delta^k t^k/((k+1)!k!)}
                          {\exp\mathcal L_p(t\delta)},\\
   a_m(h)&=[t^m]\,\partial_h\mathcal L_p(t\delta)
                                  =\langle Y_m\bar z_h\rangle .
 \end{aligned}
$$
最后一个等式直接按总荷选系数。特别 $Y_0=z_p$，$2Y_1=z_p^2\bar z_\delta-2V(p,\delta)z_p$，$a_1(h)=-S_p(\delta,h)$。给任意实多项式 $\Phi(v)=\sum_m c_m v^m$，置 $Y_\Phi=\sum_m c_m Y_m$。则
$$
 \boxed{\quad
      D\,\langle Y_\Phi\,\Theta Y_\Phi\rangle
       \le C\int\Phi(v)^2\,d\nu_{h_D}(v)
           + C\sqrt{u/D}\left(\sum_m C_2^m|c_m|\right)^2 .
      \quad}                                                        \tag{1}
$$
常数均不依赖次数。这里 $\nu_h$ 在 $h\ge0$ 时是正测度，线性依赖于 $h$，其矩为
$$
              \int v^m\,d\nu_h(v)=a_m(h),\qquad
         \operatorname{supp}\nu_h\subset
                   [-\sqrt{S_p(\delta,\delta)},\sqrt{S_p(\delta,\delta)}].
                                                                    \tag{2}
$$
若 $\delta\ge0$，支撑还在非正半轴上。$m=0$ 给总量 $V(p,h)$。这将[第三阶型的上界 (3)](pencil.md#三阶型与目标)中的一枚 $v$ 换成任意 $\Phi(v)$。

为证 (2)，用[同号齐次化](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)，把固定正源取倒数并补足相应的幂。先在稳定多项式逼近的严格正参数点 $x$ 上，对负源作实方向 $t\delta$ 的平移。$h$ 只沿负源变量取非负方向导数。由该文的实极点及齐次性证明，
$$
                \partial_h\log P(x+t\delta)
                         =\sum_j\frac{b_j}{1-t\lambda_j},
                          \qquad b_j\ge0 .
$$
$\lambda_j$ 是该直线上根的倒数，允许零，$\sum_j\lambda_j^2=-\partial_\delta^2\log P(x)$，按重数求和。$\delta\ge0$ 时所有非零 $\lambda_j$ 为负。过逼近再送正背景到所需边界点，原点值非零，总质量和支撑均一致受控，故有 (2)。有界支撑上的矩唯一性给线性依赖。实际使用 $\nu_h$ 的多项式矩时逐项线性已足够。

## 混合对数系数的两个上界

用[两个局部组](pencil.md#两个分离的局部组)的
$$
      Z(x,y;s,t)=\left\langle
          e^{-\mathrm i(x z_P+y\bar z_Q+s z_B+t\bar z_A)}
                  \right\rangle,\quad
      (P,Q,A,B)=(\sqrt D\,p,\sqrt D\,p',\delta/\sqrt D,\delta'/\sqrt D).
$$
第二组是第一组的任一镜像和平移，两中心欧氏距离在 $[D/2,2D]$。记 $\epsilon=u/D$。当 $a,b\ge1$，
$$
  |[x^a y^b s^j t^k]\log Z|
       \le C_3^{a+b+j+k}
                \min\{1,\epsilon^{1+(j+k-a-b)/2}\}.
                                                                    \tag{3}
$$
带 $\epsilon$ 的一项是[两组的对数估计 (4)](pencil.md#两个分离的局部组)。另一项直接在 $D$ 单位下取固定小复圆盘。$V(P,Q),V(P,|A|),V(|B|,Q),V(|B|,|A|)$ 一致有界，按平面正展开和同号比较，$Z$ 在原点附近一致接近一，再作 Cauchy 估计即可。

令 $s=t=l=\epsilon^{-1/4}$。对于 $m,n\ge0$，设 $Y'_n$ 为在第二组用 $p',\delta'$ 得到的同一读数。则
$$
 (-1)^{m+n+1} l^{-m-n}
               [x^{m+1}y^{n+1}]\log Z(x,y;l,l)
           = D\langle Y_m\overline{Y'_n}\rangle
                       +O(C_4^{m+n+1}\sqrt\epsilon).
                                                                    \tag{4}
$$
说明选系数的两步。首先荷平衡给 $j=n+r,k=m+r$，$r$ 可为负。$r<0$ 的项用 (3) 中的一，除以 $l^{m+n}$ 后至少少一个 $l^2$。$r>0$ 的项用 (3) 中的 $\epsilon^r$，再乘 $l^{2r}$ 仍有 $\epsilon^{r/2}$，故能按几何级数控制，$C_1$ 取足够大。只剩 $j=n,k=m$。

其次，令 $Z_L,Z_R$ 为两组各自的配分，$H=Z/(Z_L Z_R)-1$。在 $u$ 单位的小圆盘上 $H=O(\epsilon)$，由[混合系数的证明](pencil.md#两个分离的局部组)。所以 $\log(1+H)=H+O(\epsilon^2)$。所剩混合系数从 $u$ 单位恢复到 $D$ 单位只需乘 $\epsilon^{-1}$，误差为 $O(C_4^{m+n+1}\epsilon)$。$H$ 的该项取系数时，左组有一枚多余正腿，右组有一枚多余负腿。两端分母分别只含同组两种参数的乘积，故所得正好是 (4) 右侧的配对，$-\mathrm i$ 的总次幂给左端符号。

## 行列式中的两次换组

仍记 $\log Z$ 的系数取在 $s=t=l$。先在二元实稳定多项式逼近中用[行列式表示](pencil.md#二元实稳定多项式)，$M,N',U$ 同该页。可以使
$$
                    \|U\|_{\rm HS}\lesssim1,\qquad
          \|M\|_{\rm op}+\|N'\|_{\rm op}\lesssim l .
$$
第一式由 $g=\|U\|_{\rm HS}^2$ 及[放大后的一阶式](pencil.md#放大带号的两枚反端)给出。第二式用 $\|M\|_{\rm HS}^2=-\partial_{xx}\log Z$，另一项类似。为估计这个导数，在 $u$ 单位的对数中，单组部分的 $x^2$ 只含 $t^2$，回到 $D$ 单位后贡献 $O(l^2)$。两组之差用带 $\epsilon$ 的 (3)，其证明对包含两组变量、即使不含 $y$ 的项仍成立，此处只有 $s$ 至少一次时需用，$t$ 的次数比 $s$ 多二。这给同样的界。以上导数先对极限式估计，再要求逼近充分接近；固定 $D$ 时总可以做到。

写 $\widetilde M=M/l,\ \widetilde N=N'/l$。将对数行列式展开成迹的幂级数，$\log Z$ 的 $x^{m+1}y^{n+1}$ 项来自含 $m+1$ 枚 $A$ 和 $n+1$ 枚 $B$ 的有序字，这里的 $A,B$ 是[行列式表示](pencil.md#二元实稳定多项式)中的两阵。按循环顺序读字，同组相邻的两枚付 $M$ 或 $N'$，换组付 $U$ 或 $U^{\mathsf T}$。恰换组两次的字是整段正端接整段负端，全部循环移位恰好消去幂级数的分母。故
$$
 \begin{aligned}
    &(-1)^{m+n+1}l^{-m-n}
        [x^{m+1}y^{n+1}]\log Z\\
    &\hspace{25mm}
      =\operatorname{tr}(\widetilde M^m U
                            \widetilde N^n U^{\mathsf T})
                          +O(C_5^{m+n+1}\sqrt\epsilon).
 \end{aligned}                                                       \tag{5}
$$
其余每个字至少换组四次，取两枚换组处用 Hilbert–Schmidt 范数，其余全部用算子范数。因只剩至多 $m+n-2$ 次同组乘子，另得 $l^{-2}=\sqrt\epsilon$。字数至多 $2^{m+n+2}$，因此误差常数与表示的维数无关。

在 (5) 先对 $m,n$ 乘 $c_m c_n$ 求和。迹的主项用
$$
  \operatorname{tr}\big(\Phi(\widetilde M)U\Phi(\widetilde N)U^{\mathsf T}\big)
   \ \le\
       \tfrac12\left(
         \|\Phi(\widetilde M)U\|_{\rm HS}^2+
         \|U\Phi(\widetilde N)\|_{\rm HS}^2\right).
$$
两份平方展开，只需 (5) 中一边的指数为零的项，此时换组必为两次，没有余字。取逼近极限再用 (4)，因 $Y_0=z_p$，第一份平方给出
$$
                 \sum_{m,n}c_m c_n a_{m+n}(Dp')
            +O\!\left(C\sqrt\epsilon
                      \left(\sum_m C_2^m|c_m|\right)^2\right)
$$
的上界，另一份交换两组。同样可控制原配对的绝对值。最后按[远端的整体平移](pencil.md#将远端换成一枚普通正窗)，关于镜面的反射平方由两份独立小平移的配对平均控制。由 (2) 的正性，对 $Dp'$ 及 $Dp$ 的平均分别换成固定常数倍的 $h_D$ 即得 (1)。
