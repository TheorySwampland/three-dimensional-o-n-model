# 两条弱臂的亏损没有零频原子

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定有限 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，假设 W。先取热力学极限。与[先送外端的判据](../positive/mean.md)相比，这里去掉普通轴值振幅的下界，得到任意匹配两尺度上的强结论。不需要预设同点高荷是否截断。

## 结论

记 $z=s^1+\mathrm i s^2$，$V(i,j)=\langle z_i\bar z_j\rangle$，$g_L=V(0,Le_1)$，$b_L^2=\langle z_0^2\bar z_{Le_1}^2\rangle$。取[磁链](../tensor/apply.md)的宽二荷纪录 $L,R$，$L\to\infty$，$R/L\to\infty$。内端另有可积的向内控制
$$
         \sup_{1\le r\le L}(r/L)^\sigma b_r\le C b_L,
                                \qquad 1<\sigma<3/2 .
$$
内端磁核为 $G$，磁链常数为 $\alpha$。要求两端的[同点二荷响应](../saturation/dust/metric.md)匹配，
$$
              c_L,\ c_R\to c>0,\qquad c=\alpha\lim b_L/g_L .
$$
特别可取同一列可积二荷牛顿纪录且 $a_2=c>0$。令 $w_R$ 为外端非零非负光滑环带窗，按 $V(0,w_R)=1$ 规范。对任意固定有界盒 $E$，
$$
 \boxed{\quad
       L^{-3}\sum_{i/L\in E}
              \left|1-\tfrac12
                 \langle z_0 z_i \bar z_{w_R}^2\rangle\right|
                        \ \longrightarrow\ 0 .
       \quad}                                                       \tag{1}
$$
对任意 $O(L)$ 的根平移结论一致。不要求 $R g_R/(L g_L)$ 的正下界。

因此在[先固定内端再送外端](../positive/mean.md#固定有限位置)的记号中，
$$
       \boxed{\qquad
          \gamma=0,\qquad Q(t)=e^t,\qquad a_m>0
                               \quad(m\ge1).
              \qquad}                                               \tag{2}
$$
特别地，$a_4/a_2^2>0$。这里没有处理 $c=0$ 的分支。

## 两份正端及有号反端

取 $g=g_L$，$I=\delta_0/\sqrt g,\ J_i=\delta_i/\sqrt g$，$W=\sqrt g\,w_R$。令 $U(l)=u(l/L)/(L^3\sqrt g)$，$u$ 为光滑非负紧支窗，$(Gu)(0)=1$，记 $D=W-U$。在本节先固定 $i/L\to x\ne0$，简记 $J=J_i$。有
$$
 \begin{aligned}
     &V(I,U),V(I,W),V(J,W)\to1,\qquad V(J,U)\to v=(Gu)(x),\\
     &\tfrac12\langle z_I^2\bar z_{pU+qW}^2\rangle
                                    \longrightarrow c(p+q)^2,\\
     &\tfrac12\langle z_I z_J\bar z_U^2\rangle\to v,\qquad
       \tfrac12\langle z_I^2\bar z_J\bar z_U\rangle\to cG(x),\\
     &\liminf\langle z_I^2\bar z_J^2\rangle\ge2c^2G(x)^2 .
 \end{aligned}                                                       \tag{3}
$$
第一行用普通磁核和[外窗的平移响应](../saturation/dust/metric.md#把平均的单弱腿结论传回一个确定位置)。第二行的混合项用[同点换端 (6)](../positive/top.md#总次数及位势)的证明。这里只需要该处不涉及截断的两腿部分。具体地，两种同窗值均趋于 $c$，把两个窗各归一到一阶响应一。混合值上极限至多 $c$，由[宽纪录的弱腿一访上界](transfer.md#宽纪录上的结论)按前引文的小球平移法得到。下界在[一访矩阵 (1)](../traceaxis/active.md#一访的矩阵)中用两窗的差。第三行分别用[互离普通正端 (3)](../paint/product.md#结论)和[二荷的一次磁链 (2)](../tensor/apply.md#结论)，末行由该文 (3) 给出。普通窗腿与点端靠近时，普通正负配对积给可积的局部上界，用[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)逐腿抽取即可。这里及下文允许取任意共同聚点。

定义格点量
$$
  \Delta_i=1-\tfrac12\langle z_I z_J\bar z_W^2\rangle,\qquad
  B_i=\tfrac14\langle z_I^2 z_J\bar z_U\bar z_D^2\rangle .
$$
在定标有界盒上两者一致有界，先将 $D$ 换成绝对值的非负上界，再用同号 Rayleigh。记 $\Delta,B$ 为任一共同极限。要先证明
$$
 \boxed{\begin{aligned}
   &\Delta\ge0,\qquad B\le-\big(1-\sqrt{1-c}\big)\Delta,\\
   &\liminf\langle z_I^2 z_J^2\bar z_D^4\rangle\ge0 .
 \end{aligned}}                                                     \tag{4}
$$
这里 $D$ 带号，第二行不能直接对全矩使用平面展开非负性。

## 反端之差给出的稳定函数

令 $h$ 为实数，取整函数极限
$$
      F(s,t;h)=\lim\left\langle e^{s z_I+t z_J+\bar z_D+h\bar z_U}
                                                       \right\rangle .
$$
在每个 $h$ 复紧集，$s^k t^l$ 系数的模至多 $C^{k+l}/(k!l!)$。事实上将反端换成 $W+(1+|h|)U$ 后，用[同号 Rayleigh](../reconnect/pin.md#钉点后的同号源)逐根取正端。可取共同子列作复紧集一致极限。对实 $h$，$F$ 有联合实稳定多项式逼近。先把正端乘 $-\mathrm i$、反端乘 $\mathrm i$，由总荷平衡得同一函数，再对[实稳定逼近](../../continuity/cone-source.md#平面荷的逼近系数)在实轴特化。$F(0,0;h)=1$ 排除了恒零。

由 (3)，$V(I,D)\to0$ 且 $\langle z_I^2\bar z_D^2\rangle\to0$。因此[固定正源界 (2)](../reconnect/trace.md#只用非负的固定正荷源)允许在仅有正端 $I$ 的任意固定阶去掉一切含 $D$ 的项。于是
$$
            F(s,0;h)=P(hs),\quad
           P(0)=P'(0)=1,\quad P''(0)=c .
$$
$P$ 的系数非负，零点全负。它在原点负对数二阶导数为 $1-c$，故其任一零点 $r$ 满足 $|r|^{-1}\le\sqrt{1-c}$。确实在实根多项式逼近上负对数二阶是根倒数的平方和，再用 Hurwitz 即得，包括无零点的情形。

先证 (4) 第二行。实 $t$ 充分小时 $F(0,t;0)\ne0$。关于 $s$ 的对数一次导数在 $s=0$ 是 $O(t)$，负对数二阶为非负、在零处消失的实解析函数，故是 $O(t^2)$。由[头两导数的实根界](../paint/star.md#头两阶与任意阶的界)，对每个固定 $k$ 有 $[s^k]F(s,t;0)=O_k(t^k)$。因此
$$
        \lim_{a\to\infty} F(as,t/a;0)=P_0(st),
        \qquad P_0(y)=\sum_{k\ge0} y^k [s^k t^k]F(s,t;0).
$$
只有 $l\ge k$ 的项存在，故 $a\ge1$ 时由上述系数界得到复紧集一致收敛。联合稳定性让 $P_0$ 的零点全为正，因为两个开上半平面数的乘积遍历除非负实轴外的复平面。又 $P_0(0)=1$，且 $|P_0(y)|\le\exp(2 C\sqrt{|y|})$。故 Hadamard 分解只有因子 $1-y/r$，$r>0$，没有非常数指数因子。因此 $[y^2]P_0\ge0$。该系数正是所求四反端矩极限除以 $2!2!4!$。

## 零点距离约束第三阶项

对每个实 $h$，$-\partial_s\partial_t\log F(0,0;h)\ge0$。这是联合实稳定的两变量 Rayleigh 不等式，在原点附近可由下述对数导数的实轴单调性直接得到。$F_s(0,0;h)=h$，$F_t(0,0;h)=1-v+hv$，而 $F_{st}(0,0;h)$ 的 $h^2$ 系数为 $v$，由 (3)。故该非负式关于 $h$ 至多一次，在整个实轴必为常数。代 $h=1$ 得常数为 $\Delta$。特别
$$
            F_{st}(0,0;0)=-\Delta .
$$
取 $h>0$，写
$$
          R_h(s)=\partial_t\log F(s,0;h).
$$
此函数把上半平面映入闭下半平面。对逼近式固定 $\operatorname{Im}s>0$，各 $t$ 根均在闭下半平面，取 $t=0$ 处对数导数，再取限即可。沿实轴无极点处导数非正。更精确地，
$$
          \left|[s^2]R_h(s)\right|
                        \le h\sqrt{1-c}\,(-R'_h(0))
                         =h\sqrt{1-c}\,\Delta .                    \tag{5}
$$
为证，在实稳定多项式逼近上同样取比。它是实有理函数，极点只可能是分母的实零点。上半平面的映射性质迫使每个极点为单极点且留数非负，余下的多项式至多一次、斜率非正。由各极点 $r$ 的部分分式，一次项的负值至少为所有留数除以 $r^2$ 之和，二次项的绝对值至多为留数除以 $|r|^3$ 之和。逼近分母趋于 $P(hs)$，任何严格小于 $1/(h\sqrt{1-c})$ 的闭圆盘最终都无零点。先取极限再放大圆盘即得 (5)，$c=1$ 时允许任意半径。

已证 $[s^2 t]F(s,t;0)=0$，故
$$
  [s^2]\partial_t F(s,0;h)=hB+O(h^2),\qquad
  [s^2]R_h=h(B+\Delta)+O(h^2).
$$
第一式按三枚反端展开，$h$ 的系数为 $3/(2!3!)$ 乘相应矩。第二式用分母 $P(hs)=1+hs+O(h^2 s^2)$ 和 $F_{st}(0,0;0)=-\Delta$。将 (5) 除以 $h$ 再送 $h\downarrow0$，即得 (4) 第一行。

## 横场判别式排除正亏损

固定紧环 $E$ 与原点有正距。允许任意格点表 $0\le\eta_i\le\mathbf1_{\{i/L\in E\}}$。在[四阶展开](jet.md)中取
$$
               \lambda_i=\frac{\eta_i}{L^3g},\qquad
                   A_i=\tfrac12\langle z_I^2\bar z_{J_i}\bar z_U\rangle .
$$
该页 (1) 的特殊端响应界由 (3) 及 $V(i,I),V(i,U),V(i,W)\lesssim\sqrt g$ 给出。平方核的积分界由[向内幂界 (3)](../reconnect/kernel.md#两个尺度)和 $2\sigma<3$ 得到，该处由可积纪录推普通幂界的论证不需要振幅比。该页 (2) 即 (3) 第二行。因此对任意固定实 $\rho$，其 (3)–(4) 给
$$
  \liminf L^{-3}\sum_i\eta_i
       \left[(A_i+\rho^2 B_i)^2+
                 c\left\langle z_I^2
                 (Y_{J_i}^2-Z_{J_i}^2)e^{\mathrm i\rho\bar z_D}
                                                \right\rangle\right]\ge0 .
                                                                    \tag{6}
$$
这里 $X=s^1,Y=s^2,Z=s^3$，$Y_{J_i}=Y_i/\sqrt g$ 等。在无穷体积使用有限图引理时，对每组 $L,R$ 先取足够大的周期逼近，(1) 的界保持且所需固定阶系数可同时逼近。也可以沿任意违反 (6) 的子列作此对角选择。

按平面荷平衡将 (6) 中的期望展开为
$$
  -\frac14\langle z_I^2\bar z_{J_i}^2\rangle
  -\frac{\rho^2}{2}\left\langle z_I^2\bar z_D^2
         \left[\frac{X_{J_i}^2+Y_{J_i}^2}{2}-Z_{J_i}^2\right]\right\rangle
  -\frac{\rho^4}{96}\langle z_I^2 z_{J_i}^2\bar z_D^4\rangle .
$$
加权求和后中项的上极限非正，由[正交实横场 (8)](jet.md#正交实横场给出的二阶差)。末项由 (4) 也是如此。首项由 (3) 有严格负上界。所有移动位置的单点上界在 $E$ 内一致，因每个企图违反的点列都可再取共同聚点。故
$$
 \boxed{\quad
    \liminf L^{-3}\sum_i\eta_i
        \left[(A_i+\rho^2 B_i)^2
                         -\tfrac12 c^3 G(i/L)^2\right]\ge0 .
       \quad}                                                       \tag{7}
$$

$A_i$ 在 $E$ 内有正的上下界。若对某个 $\epsilon>0$，$B_i\le-\epsilon$ 的点数沿子列至少为 $\epsilon L^3$，则这些点的 $-A_i/B_i$ 同在一个有界正区间中。在此区间取足够细的有限网，沿进一步子列取同一枚网点 $\rho^2$，使一批至少 $\epsilon' L^3$ 个点上有
$$
               (A_i+\rho^2 B_i)^2
                         \le \tfrac14 c^3\min_E G^2 .
$$
取 $\eta$ 为这批点的示性函数，与 (7) 矛盾。因此 $B_i$ 的负部在格盒一阶范数中趋零。(4) 第一行与 $c>0$ 遂给 $\Delta_i$ 的一阶范数趋零。用同号上界 $\tfrac12\langle z_I z_{J_i}\bar z_W^2\rangle\le V(I,W)V(J_i,W)$ 放回原点附近的小球，即得 (1)。平移根后，外窗相应平移的代价是 $O(L/R)$ 乘非负光滑大窗，由逐对上界即可一致略去。

## 先送外端

在[固定位置的平移不变表](../positive/mean.md#固定有限位置)中先固定 $L$，再将 $R$ 选到足够大，使 (1) 所用有限表与 $H_2(0,i)$ 的误差至多 $1/L$。这允许每个 $L$ 的选择不同，仍有 $R/L\to\infty$。由 (1) 对增长盒平均 $1-H_2(0,i)$ 趋零。按该文 (4)，所得极限恰为零频原子 $\gamma$。再用该文[一元实根极限](../positive/mean.md#一元整函数的次数)及[正荷判据](../positive/mean.md#判据)得到 (2)。没有使用[等根分支](../positive/rank.md)的截断假设。
