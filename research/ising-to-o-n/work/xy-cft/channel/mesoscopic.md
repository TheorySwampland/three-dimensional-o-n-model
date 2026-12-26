# 两个接线谐波的原格单位及真盒预测

**条件定理，研究推导待复核。** 取三维零场自由 XY，$\beta_\chi$，假设[非零全格距磁极限](../normalization.md)及[标准柱曲率](../../os/vector/twist.md)一致有界。写
$$
  z_i=e^{\mathrm i\theta_i},\quad
  g_s=E z_0\bar z_{s e_1}=a_s^2,\quad
      b_s^2=E z_0^2\bar z_{s e_1}^2,\quad
      u_1(s)=a_s,\quad u_2(s)=b_s,\qquad
      D_1=\Delta,\quad D_2=D .
$$
两单位正规变化指数分别为 $-\Delta,-D$，其中 $1/2<\Delta,\ 2\Delta<D<3/2$，见[二荷正规变化](../pole/harmonic.md)与[严格上端](../endpoint/coincidence.md)。以下 $L(s)=\exp(C\sqrt{\log(2+s)})$，常数在各式中可增大。

## 接线的二次谐波

设 $\tau_j(s,R)$ 是 $Q_s,\partial Q_R$ 分别锁为一枚自由角后，相对角的第 $j$ 谐波。则对 $1\le s<R$、$j=1,2$ 有
$$
     \boxed{\qquad
      c\,\frac{u_j(R)}{u_j(s)}
        \le\tau_j(s,R)\le L(s)\,\frac{u_j(R)}{u_j(s)}.
             \qquad}                                               \tag{1}
$$
下界用[两道真壳的传递](../wire.md#两张角表的共同转角)，将中心第 $j$ 谐波响应同时在半径 $s,R$ 处按[全正比较 (1)](../crown.md)换成本荷单位。上界的一荷式见[小盒替换 (4)](../smoothing/exchange.md#远端含任意接线)。以下证明二荷上界。

固定倍率 $R/s$ 用 $\tau_2\le1$ 与正规变化即可。取 $R\ge C_0 s$，$C_0$ 充分大。先将 $\partial Q_R$ 接成点 $*$，用[小盒替换 (1)](../smoothing/exchange.md#小盒替换)处理 $P=2*$，得
$$
          \tau_2(s,R)\le
            \frac{L(s)}{(s^3a_s)^2}
                      \sum_{x,y\in Q_{10s}} E_{\partial Q_R=0} z_xz_y .
$$
这里将 $*$ 固定为零角后，两个负腿的矩等于两个正腿的矩。置 $d_l=b_l/g_l$。由[正边界两枚同号腿 (2)](../amplitude/split.md#结论)及标准柱界给的一荷上界，有
$$
                   E_{\partial Q_R=0} z_xz_y
                     \le C b_R/d_{1\vee |x-y|_\infty}
                     \le C' b_R/d_s .
$$
末步用 $d_l$ 的正规变化指数 $-(D-2\Delta)<0$，允许 $x=y$。相加并用 $d_s a_s^2=b_s$ 即得 (1)。按 Ginibre 上界也适用于任何删弱子图。式中 $L$ 的参数是小半径，尚未去掉这项损失。

## 有界读数与单镜

令 $\mathcal P_1 f=f-\mu f$，$\mathcal P_2 f=(f(s)+f(-s))/2-\mu f$，$\mu$ 取全格边缘，$-s$ 指对 $f$ 使用的全部角同时反号。$f$ 支在 $Q_s$，实且模至多一。对于 $h\ge C s$，记 $t_h$ 为沿任一坐标在高度 $h$ 的反射范数。则
$$
                  t_h(\mathcal P_j f)
                        \le L(s)\,\frac{u_j(h)}{u_j(s)}.            \tag{2}
$$

事实上有带预测单位的双端界。取同半径两盒相距 $h\ge C s$，$F,H$ 分别支在两盒，模有界但不必一致有界。$j=2$ 时要求两者在内部同时反号下不变，$j=1$ 时不限。写 $m_{2s}$ 为各自[内壳预测单位](collar.md)。则
$$
    |\operatorname{Cov}(F,H)|
            \le L(s)^2\frac{u_j(h)^2}{u_j(s)^2}
                                   m_{2s}(F)m_{2s}(H).             \tag{3}
$$
说明二荷部分的改动。在[分别断开两只核心](collar.md#首先断开两只核心)后，仍用该文 (4) 的逐表恢复权，内沿活跃数记为 $k,l$。在各端抹去共同反号。对每份活跃号的商图样，按[四分之一转 (2)、(3)](../screen/even.md#四分之一转)，其联合密度对独立密度的绝对差至多
$$
         C 2^{k+l}\tau_2(P,Q)\,d\rho\,d\tau ,
$$
$P,Q$ 是两只恢复环，$\rho,\tau$ 是两份无号记录边缘。此处放入的 $U_F,V_H$ 经不活跃号平均后，在各商图样上分别由
$$
           C2^k m_{2s}(F)\bar a,\qquad
           C2^l m_{2s}(H)\bar b
$$
上盖，$\bar a,\bar b$ 仍取各自正恢复权的独立号平均。求和后使用[两套非负 Walsh 系数 (6)](collar.md#两套非负的-walsh-系数)，其中底数六可换成任一固定数。因此该文 (5) 可将 $T^2$ 换成 $\tau_2(P,Q)$，两份核心的分母按同文 (3) 处理。一般读数用[内部字符](character.md#先按活跃标签作-fourier-展开)的 $T$ 界，$T$ 与 $\tau_1$ 在此处可比。

把两端分别锁为自由角后，给定各自半径 $h/4$ 的整壳，端角条件独立，各自第 $j$ 谐波模至多为 $C\tau_j(32s,\lfloor h/4\rfloor)$。增边补回删弱图、用 (1) 及固定倍数比较，就得到 (3)。令另一端是镜像即得 (2)，右侧还可乘 $C m_{2s}(\mathcal P_j f)$。

## 完整真角外部的任意阶

$X_x$ 表 $x+Q_s$ 的真角按本盒坐标读取，$Y$ 表 $Q_R$ 的完整外部，可含边界。令 $\nabla^\beta$ 作用于位置 $x$，$k=|\beta|$ 固定。则对 $R\ge C_0 s$，$q\ge1$ 固定有限，
$$
 \boxed{\qquad
       \left\|\sup_{\substack{x\in Q_{R/32}\\ |f|\le1}}
           |E[\nabla^\beta(\mathcal P_j f)(X_x)\mid Y]|\right\|_q
                   \le C_{\beta,q}R^{-k} L(s)
                                      \frac{u_j(R)}{u_j(s)} .
       \qquad}                                                       \tag{4}
$$
原全格或 $Q_{4R}$ 自由图均成立，中心化仍用全格。允许先读完外部再选择位置和本盒测试。

给出保留原格比值的细节。在[完整外部的全阶尺度比较 (3)](spacing.md#有限分箱作为一张表)取有限分箱 $f_i$。按 (2) 后的预测单位界，
$$
          \sum_i t_h(\mathcal P_j f_i)
                 \le C L(s) u_j(h)/u_j(s),
$$
因为 $\sum_i m_{2s}(\mathcal P_j f_i)\le2$。取固定 $D_j<\alpha<3$，正规变化给
$$
                 u_j(l)/u_j(R)\le C_\alpha(R/l)^\alpha,
                                             \qquad 1\le l\le R .
$$
在[单镜到壳的二幂求和 (6)](spacing.md#只按二幂求和一次)取次数 $b>k+\alpha$，即可全程保留
$R^{-k} L(s) u_j(R)/u_j(s)$。起始半径 $\asymp_\beta s$ 的差分界只需用同文固定比例的 $C_\beta s^{-k}$。于是先取得任一固定位置的条件测度变差一阶界。

在[位置平均的递推 (3)](power.md#先控制给定同一张壁后整组位置的和)把归一化 $(n/s)^\alpha$ 改成
$$
                    u_j(s)/(L(s)u_j(n)).
$$
由上一段的一阶界，两个参考中仍有一致一阶矩，比例小时直接用平凡变差。递推中从边长 $n$ 的母盒到边长 $l\asymp n/K$ 的子盒，归一化之比至多 $C_\alpha K^\alpha$，故该文的 $C K^{\alpha-3}$ 不变。这就给归一后位置平均的所有固定阶矩。最后在[格点卷积拆分 (4)–(6)](power.md#同时使用低阶大矩和高阶小矩)的尺度 $l$，大矩一侧至多为
$$
            C l^{-k}\frac{L(s)u_j(l)}{u_j(s)}
                \le C R^{-k}\frac{L(s)u_j(R)}{u_j(s)}
                                  (R/l)^{k+\alpha}.
$$
当 $l<s$ 用平凡界和正规变化调整常数。一阶差项多付 $(l/R)^b$，取 $b$ 充分大插值后仍可求和。再按三方向离散 Sobolev 取位置上确界，得 (4)。
