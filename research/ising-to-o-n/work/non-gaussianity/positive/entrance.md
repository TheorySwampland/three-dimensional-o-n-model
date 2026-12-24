# 一条接入桥在局部首次出界以前不因加第二条而放大零测集

**研究推导，待复核。** 三维最近邻球面，取[远端响应的二阶极限](column.md)的周期端点 $\beta_*$、W、$r\ll s$、$c_r,c_s\to a_2>0$、内外窗 $p,g,W$，要求两端有[远反射](../arrival/flux.md#任意盒内读数的两个极限)所需的牛顿二点输入，并另假定
$$
                       \liminf\frac{s g_s}{r g_r}>0.
$$
允许这个比值不趋于一。先取偶周期热力学极限。用 $X,Y,Z$ 表相互正交的格点实色，含 $\sqrt2$，$z=(X+\mathrm iY)/\sqrt2$。各窗非负光滑，内窗按普通磁单位，外窗满足 $V(0,W)=\sqrt{g_r}$。

## 结论

以 $\mu_{pW}$ 表一条普通桥，$\pi_{pg}$ 表[同窗外腿的两条接入桥](order.md#结论)，有编号的两端分别为 $p\to W$、$g\to W$。以 $r$ 为空间单位，在第一条上从 $p$ 读到首次出某个固定大盒，不预付出界点的停留。允许更早的任意实际停止规则，使得已读资料支于该盒，停止时留一枚活动点，外端尚未读取。设 $E$ 只读这份前缀。

固定 $N=3,4$。可先指定一枚大内窗 $F$，其选择在下节说明。若在完整的 $p\to F$ 普通桥下 $E$ 的质量趋零，则
$$
                      \boxed{\qquad \pi_{pg}(E)\longrightarrow0 .\qquad}     \tag{1}
$$
这里在桥先结束而未达到所需停止时不计 $E$。结论允许格点历史任意变化的筛选。下面直到最后的单调性均对每个固定有限 $N\ge3$ 有效。证明不会假设第一条桥的后验外端响应有一致二阶矩。

## 一根外腿的二阶界

记停止资料为 $\gamma$，活动点为 $x$，已读部分用去的时间为 $\mathbf1-q$。先把[实际时间密度](../traceaxis/active.md#普通链的绝对时间)中已读部分的裸步权、起点权及径向配分比合成 $d\lambda$，故换用不同的未读端 $H$ 后，给前缀的测度是 $V_q(x,H)d\lambda$。若 $H$ 在已读区域也有质量，此式只计达到停止且尚未结束的部分。对给定停止资料下文用
$$
   a=V_q(x,F),\qquad b=V_q(x,W),\qquad c=V_q(F,W),\qquad
   B=\tfrac12\langle z_x z_F\bar z_W^2\rangle_q .
$$
四者都非负，$B\le bc$ 是[同号 Rayleigh](../reconnect/degree.md#光滑横场)。按第二条也从尚未扣减的图开始作共同配对，$\pi_{pF}$ 的前缀测度恰是 $B\,d\lambda$，没有归一到概率。

令 $F$ 在整个停止区的邻域上严格正，并支配 $g$ 和 $p$ 在包围停止区的六张坐标面上的每一份镜像 $p^\theta$，镜面与该区留固定正间隙，面距原点为 $Lr$，$L$ 充分大固定。允许用大的光滑包络覆盖取整。于是
$$
                       \int b^2/a\,d\lambda\le C.                 \tag{2}
$$
实际上把任意有界实筛选 $v$ 作为一份局部一荷 $U_v$，如[单前缀的反射 (4)](../reconnect/prefix.md#前缀是一枚局部带荷读数)。两侧的停止资料互离，故该页的同一路拼接和 Cauchy 给
$$
         \|U_v\|_\theta^2\le
                 \int |v|^2 V_q(x,p^\theta)\,d\lambda
                        \le\int |v|^2 a\,d\lambda.
$$
把这一反射范数按[远间隙衰减 (1)](../../continuity/prediction.md#结论)送到面距正比于 $s$ 处，外侧格点腿的反射范数为 $O(\sqrt{g_s})$。外窗的总权为 $O(\sqrt{g_r}/g_s)$，逐点选分面，得
$$
    \left|\int v b\,d\lambda\right|^2
            =|\langle U_v\bar z_W\rangle|^2
      \le C\frac{r g_r}{s g_s}\int |v|^2a\,d\lambda .
$$
由对偶得 (2)。若在有限周期盒使用，可对每个固定 $r,s$ 取充分大周期。具体地，$U_v$ 的一致有界性及等度连续性对 $|v|\le1$ 成立，因固定盒内的已用停留有阶乘体积界，改半径的作用对原自旋有统一导数界。由此最后一个不等式在周期盒上只多一个对 $|v|\le1$ 一致趋零的加项。固定 $r,s$ 时 $b/a$ 在全部余图有有限的统一上界。事实上 $a\ge 2q_x F_x/N$，而按其余自旋给定后，$x$ 处的实际自旋均值为 $O(q_x)$，因该点的场至多是单位方向下的 $6\beta_*\sqrt{q_x}$。$W$ 不含 $x$，故 $b\lesssim q_x\|W\|_1$。这就允许在取热力学上极限以前代入 $v=b/a$。

## 逃逸集上的三个配对

反设沿某子列 $\int_E a\,d\lambda\to0$，但 $\int_E B\,d\lambda$ 有正下界。只需处理 $\pi_{pF}$，因它支配 $\pi_{pg}$。先由 (2) 把 $E$ 限制到
$$
                b^2\le C_0 aB,\qquad
                 B>0,\quad c\ge B/b,\quad b/(ac)\le C_0 ,           \tag{3}
$$
仍有固定正质量。后两式由 $B\le bc$ 得到。可略去 $a=0$，因余量严格正时活动点仍能到达 $F$。

对固定 $t>0$，用 $P=P_q(tF)$ 并置
$$
            D(t)=\frac1t
              \langle Y_xY_F X_W e^{t X_F}\rangle_q .
$$
它等于从 $q$ 开一条 $x\to F$ 桥后，积分余图上的 $P_{q_*}(tF)K_{q_*}(F,W;t)$。每条真实桥从 $p$ 到 $F$ 的这项读数由[完整普通桥的二阶极限 (1)](column.md#结论)控制。故在 $E$ 上先取条件 Cauchy，再用这份一致可积性，有
$$
 \int_E D(t)^2/a\,d\lambda\to0,\qquad
     \int_E B\left(\frac{D(t)}{ac}\right)^2d\lambda
              \le C_0\int_E D(t)^2/a\,d\lambda\to0 .               \tag{4}
$$

接下来以 $s'=t^2/2$ 记实场的平方参数。考察
$$
      H(s')=\frac{\langle z_x\bar z_W^2 e^{t X_F}\rangle_q}
                                      {2\sqrt{s'} B}.
$$
在 $E$ 的 $B\,d\lambda$ 测度下，它的每个固定系数依概率趋于 $\exp(s' G(F,F))$ 的相应系数。只须将正荷 $z_x$ 连出的腿分类。

* 它接一根 $\bar z_W$ 时，两种选择抵消分母的二，余下一根 $\bar z_W$ 接源中的 $z_F$，给 $\sqrt{s'}$。留下的是给定前缀后一份 $\pi_{pF}$ 的末图磁指数按条件平均，故用[两条接入桥的余图 (2)](scale.md#结论)。
* 它接 $\bar z_F$ 时，两根 $\bar z_W$ 都接 $z_F$，因而给 $s'/(2 B)$ 乘从 $q$ 开 $x\to F,F\to W,F\to W$ 后的末图磁指数积分。按 $B\,d\lambda$ 取平均，三条桥在 $E$ 上的总质量至多
$$
             \int_E V_{q_*}(F,W)^2\,d\mu_{pF}\to0 .
$$
  先读完 $p\to F$，再用同号上界和[二阶极限](column.md#结论)。在三桥下所有固定阶的末图磁矩有二阶界，由[两条接入及任意普通桥](scale.md#结论)，故每个固定系数也消失。

于是可沿子列在 $E$ 中选择满足 (3) 的确定前缀，使 (4) 中 $D(t)/(ac)\to0$ 对全部正整数 $t$ 成立，并且 $H$ 的系数有上述极限。

## 普通窗只可能余下两根

在选出的图及前缀上，把 $P_q(tF)$ 和 $H(s')$ 用稳定多项式逼近，根倒数参数降序分别记作 $\lambda_i,\eta_i\ge0$。按[两侧交错 (4)](../../large-charge/uniformtilt.md#保留两侧的交错)，
$$
                      \lambda_{i+2}\le\eta_i .
$$
这里先连续两次插入 $\bar z_W$，再插入 $z_x$，总荷绝对值依次为 $1,2,1$。该交错只用[球面上的两个独立荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)的右半平面稳定逼近，非负窗偏导由加新源变量实现。已有的非负半径吸收入边和测试。可先在每张图取逼近极限，正的离散根参数保留交错，指数因子可按许多小根处理。

由头两阶系数，$\sum_i\eta_i\to G(F,F)$ 且 $\sum_i\eta_i^2\to0$。所以 $\sum_{i>2}\lambda_i$ 有界，$\sum_{i>2}\lambda_i^2\to0$。记 $d_q=V_q(F,F)^2-\langle X_F^4\rangle_q/3$，则
$$
  \lambda_1+\lambda_2\le\sqrt{2d_q}
                   \le\frac2{\sqrt{N+2}}\, V_q(F,F) .
$$
末步用[全色旋转和 Jensen](../spur/single.md#证明)。因 $2/\sqrt{N+2}<1$，总和 $V_q(F,F)$ 有界。故对任一非负 $u$，函数
$$
              \frac{K_q(u,F;t)}{V_q(u,F)}
$$
的任一聚点均为 $\int(1+t^2 y/2)^{-1}d\sigma(y)$，$\sigma$ 是支在零和至多两个正点的概率。这是[同窗的单腿交错及极点式](../traceaxis/tilt.md#与普通源相同的交错)，因波动项只能来自配分的根，聚点中的非零根至多两枚。此处 $K_q(u,F;t)$ 的实场始终是 $tF$。

## 三、四分量的排除

在这些分量下，$tK_q(u,F;t)=\langle X_u\rangle_{q,tF}$ 不减，见[同轴磁化 (3)](../spur/lock.md#第一枚根不能单独消失)。对 $u=x,W$ 同时取上述聚点。两份 $\sigma$ 都有正的零点质量，否则相应归一磁化在每个固定正 $t$ 上为正，却在 $t\to\infty$ 时趋零。

在 $tF$ 场上再给 $X_W$ 加实场 $v$。由共同转动，
$$
      \langle X_x\rangle_{q,tF+vW}
          =t\langle Y_xY_F\rangle_{q,tF+vW}
                           +v\langle Y_xY_W\rangle_{q,tF+vW} .
$$
在 $v=0$ 微分即得
$$
 0\le \operatorname{Cov}_{q,tF}(X_x,X_W)
     = \langle Y_xY_W\rangle_{q,tF}
                +t^2\{D(t)/P-K_q(x,F;t)K_q(W,F;t)\}.
$$
还可用 $\langle Y_xY_W\rangle_{q,tF}\le b$。具体将 $X,Y$ 放入不同的两个正交块，每块至多二维，给定平方振幅后，两块角度独立。$X$ 块加场配分比是其振幅的递增函数，$Y$ 块的二点是递减函数。前者可按非负场系数展开后用角度比较，后者直接用角度比较。振幅格条件和同轴协方差的符号同[上述两块证明](../spur/lock.md#第一枚根不能单独消失)。

除以 $ac$，先对每个固定正整数 $t$ 取限，按 (3)、(4) 及 $P\ge1$，
$$
          t^2\prod_{u=x,W}\int
                  \frac{d\sigma_u(y)}{1+t^2 y/2}\le C_0 .
$$
令 $t\to\infty$ 与两份零点质量均正矛盾，得 (1)。五分量及以上仍需排除此处具有有限根的局部情形。本页也没有把 (1) 用于从一个远窗到另一个远窗的无权桥。
