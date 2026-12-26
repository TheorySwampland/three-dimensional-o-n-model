# 一次二荷标记与一次普通标记的正交乘积

**原格推导，待复核。** 在[远端横向二荷](remote.md)的三维临界自由 XY 及 W 下，仍记 $m=M(h)$、$K=\langle Y Y\rangle_h$、$\chi=m/h$、$S_i=\sin2\theta_i$，另写 $U_i=\cos2\theta_i$。取齐次正场 $h>0$ 和尺度 $s$，满足
$$
                  c_0 a_s\le m\le\epsilon_0 a_s,\qquad
                  q=hms^3\to0 .
$$
$\epsilon_0$ 取[整层磁矩](../pressure/net.md#结论)的充分小常数。下文的幂次取自[二荷正规变化](../pole/harmonic.md)，特别 $2\Delta<D_2<3/2$。

在一份物理自旋上令
$$
         A_{xy}=S_x X_y,\qquad B_{xy}=U_x Y_y .
$$
取固定小常数 $\kappa>0$，点对权 $|w_{xy}|\le s^{-6}$，支于 $|x|_\infty,|y|_\infty\le s/100$、$|x-y|_\infty\ge\kappa s$。给第二份独立同律的自旋加撇，令
$$
     T=\sum_{xy} w_{xy} A_{xy} B'_{xy} ,\qquad
     T^\top=\sum_{xy} w_{xy} B_{xy} A'_{xy}.
$$
若 $F$ 是 $T,T^\top$ 任一者，$H$ 也可用另一张权表并可将位置作任意格点立方对称，记 $\tau_z$ 表平移。取 $d\asymp s$ 为正整数。有
$$
 \boxed{\quad
  \sum_{\substack{z\in d\mathbb Z^3\\ |z|_\infty\ge s}}
    \left|\langle F\,\tau_z H\rangle_h\right|
       =o\left(\frac{b_s^4 m^4}{hms^3}\right).
 \quad}                                                            \tag{1}
$$
全格平移求和时将右边乘 $s^3$。小量在上述权表上一致。可以把允许的形状放大任意固定倍，只须把 $s$ 换为固定倍尺度并相应缩小 $\epsilon_0$。

此估计的用途是[开迹交点](../conductance/contact.md)在一条迹上另计一次附近的份额。取物理角为 $\theta=\alpha+\delta$，$\theta'=\alpha-\delta$，则
$$
 \sum_{xy} w_{xy}(\sin4\delta_x\sin2\delta_y-
                         \sin4\alpha_x\sin2\alpha_y)
                            =-2(T+T^\top) .                         \tag{2}
$$
故两处这类差的远端积已满足 (1)。这里没有把差展开后的每项当作非负路径质量。

## 一枚普通横腿保留的行和

在有限图上取[实色横向路](../arm/vacuum.md#记号与抽路) $\mu_{yv,h}$。记 $T_i(\gamma)=1-p_i^2$ 为路径消耗的绝对时间，余图记号 $\langle\cdot\rangle_{p,h}$ 在二荷读数中计入 $p_i^2$。若 $x\ne u$，则
$$
 \begin{split}
 \langle B_{xy} B_{uv}\rangle_h=\int \big[
      &\langle U_x U_u\rangle_{p,h}
            -T_x(\gamma)\langle U_u\rangle_{p,h}
            -T_u(\gamma)\langle U_x\rangle_{p,h}
            +T_x(\gamma)T_u(\gamma)\big]\,d\mu_{yv,h}.
 \end{split}                                                       \tag{3}
$$
确实 $U_i=X_i^2-Y_i^2$，把两枚新腿接回原有配对段。在所抽横路上接合时贡献负的时间，在横路外就是余图的读数。也可直接用[振幅分解](../../embedding/association/harmonic-bridge.md#保留两根普通腿)将所抽路的颜色改为第二轴，第一轴全部实场腿不在这条路上，仍留在余图。给定路径后在 $i$ 的第二轴平方为 $T_i(\gamma)$ 加余图第二轴平方，第一轴平方只有余图部分。

取任意固定 $C_0$，令 $D_y(\gamma)$ 为路径在 $Q_{\lfloor C_0s\rfloor}(y)$ 的绝对时间和。对齐次正场的自由盒，固定 $h,s,y$ 后有
$$
       \limsup_\Lambda\int D_y(\gamma)^2\,d\mu^\Lambda_{yh,h}
                              \le C m (s^3 b_s)^2 .                 \tag{4}
$$
这是[真实场腿的局部矩 (2)](../amplitude/planar.md#从一枚真实场腿消去二荷上界的对数)的体积版。说明其三维适用性。齐次场下所有反射和平移均可在三维做，[该文 (3)](../amplitude/planar.md#一枚特别端的费用)所用的带一枚 $\star$ 的上界适用于任意三维固定倍率分离的点。具体地，单腿至 $\star$ 的三点上界若两位置不在一坐标层，可用[只移一枚远腿的比较](../amplitude/face.md#一枚平面外的普通腿)，或在三维同时定义该文的上确界 $Z$。后一做法中 $k$ 枚标记互距及与 $y$ 的距离都至少 $\rho r$ 时费用仍是 $C_{k,\rho} Z m b_r^k$，分格内子格数改为 $O(L^3)$。取 $D_2<\nu<3$ 和 $k>2$ 使 $k(3-\nu)>3$，尺度代价 $r^3 b_r$，即可吸收子格和。最后将辅助点 $w$ 在距双荷中心 $\asymp r$ 的体窗中平均，以 $r^{-3}$ 乘一阶时间替代平面平均，仍得 $Z\le C_k(1+Z^{1/k})$。由此有边长 $s$ 的任意体窗时间的 $k$ 阶界，按总质量 $m$ 插值及固定倍覆盖即得 (4)。只须有界热力学极限的上界。

以 $v$ 为第二个普通腿位置，在距 $y,v$ 至多 $C_0s$ 的盒内分别平均 $x,u$，各点权至多 $C_1s^{-3}$。写 $\operatorname{av}_{x,u}$。由 (3) 得
$$
   \boxed{\quad
    \sum_{|v-y|_\infty\ge(2C_0+1)s}
           \operatorname{av}_{x,u}
                    |\langle B_{xy} B_{uv}\rangle_h|
                    \le C b_s^2\chi .
   \quad}                                                          \tag{5}
$$
具体地，前一项由 Ginibre 至多未削弱图的 $\langle U_x U_u\rangle_h$，后者由二荷点积上界、[弱磁化平面](../amplitude/layer.md#层内的初步比较)及反射压缩至多 $C b_s^2$。两枚单点均值也至多 $C b_s$。因此右边只须积分
$$
            C\left[b_s^2+s^{-6}D_y(\gamma)^2
                                  +s^{-6}D_v(\gamma)^2\right] .
$$
第一项按 $K$ 行和求和。第二项乘 $h$ 后先在有限盒把 $v$ 求和，应用 (4)。第三项相应地要从 $v$ 反向读路，先把 $y$ 求和。

具体地，在有限自由盒中先只取远端位移的一个有限集，同时对全部可行 $y$ 求和并除以体积。右侧两项时间可同时以上界 (4) 控制，允许同时扩大到全部点对。为保证对起点一致，(4) 的分格证明中，所有上界用到的标记矩均可按 Ginibre 增边至齐次全格，底层的单端总质量也至多 $m$。故同一常数对所有自由盒和起点成立。左侧各物理矩按增边和内部点夹逼在体积平均中收敛，按绝对值也成立。然后放开有限位移集。这就是 (5)，只用物理矩的极限。允许对各个 $(y,v)$ 分别选取任意具所列点权上界的窗。

## 远端另一因子

对任一所用点对 $x,y$，单个 $A_{xy}$ 关于 $Y$ 反号为奇，且其六面反射平方范数在距原点 $\lfloor s/10\rfloor$ 处至多 $C b_s^2 m^2$。事实上展开每个正弦或余弦后的四枚中心两两相距 $\asymp_\kappa s$，两枚二荷两枚普通荷。净荷为零时用[带两枚反号双荷的六腿估计](../amplitude/layer.md#分离二荷的固定阶上界)，非零时用[整层净荷 (1)](../pressure/net.md#结论)。两种证明在齐次场中都允许三维中心。$B_{xy}$ 同理。若需核对混合性，对这两种固定大小读数，分别把两组上的 $Y$ 奇次标签展开，至少有一条横向路贯穿，两端只保留 $K$ 后其余有界，故随间距趋零。由[六面预测](remote.md#两个远端)，当两组中心相距 $l\ge s$ 时，
$$
 |\langle A_{xy} A_{uv}\rangle_h|+
 |\langle B_{xy} B_{uv}\rangle_h|
                  \le C b_s^2 m^2 s/l .                             \tag{6}
$$

在同一份 $T$ 的两次读数间求积，展开后每项是两个 $A$ 的内积乘两个 $B$ 的内积。对任何固定立方对称 $\vartheta$，有
$$
       \sum_{|z|_\infty\ge s}
             |\langle T\,\tau_z\vartheta T\rangle_h|
                           =o(b_s^4m^2\chi) .                       \tag{7}
$$
先对 $s\le l\le Ls$ 用 (6) 两次，上界为 $C_L s^3 b_s^4 m^4$，除回所用单位是 $C_L q$。更远时对 $A$ 用 (6) 的 $1/L$，对 $B$ 用 (5)。确实对于给定 $y$，每个目标普通位置 $v$ 至多来自 $O(s^3)$ 种平移，刚好抵消一份 $s^{-3}$。最后送 $L\to\infty$ 即可。$T^\top$ 也满足 (7)。

## 从全行移到轴上

为处理 $T$ 与 $T^\top$ 相乘，不能先对每项单独取绝对值再沿纵向普通腿求行和。以下先把 (7) 移到轴上。

记 $F=T$ 或 $T^\top$。在乘积态上选一法向和坐标正负号，令 $C(t,z)$ 为 $F$ 与其沿该法向相隔 $t$ 的镜像再作横向平移 $z\in\mathbb Z^2$ 的相关。取所有 $t\ge 2s$ 且 $|z|_\infty\le \epsilon t$。反射正性与[谱锥](../../ward/flux/cone.md#联合谱的下界)给
$$
    C(t,0)\ge0,\qquad
    |C(t,z)-C(t,0)|\le C_*\epsilon C(\lfloor t/2\rfloor,0).
$$
确实两个能量相加控制横动量和，余下的 $t-\lfloor t/2\rfloor$ 格中用 $|e^{\mathrm i p\cdot z}-1|\lesssim |z|E$ 即得。也可对整个乘积态直接用同一份谱锥。以横向小盒平均后乘 $t^2$，对 $t\ge2s$ 求和并用 (7)。后一项至多 $C'\epsilon\sum_{t\ge s}t^2 C(t,0)$，取固定 $\epsilon$ 足够小吸收，前端的 $[s,2s]$ 直接用 (6)。各和式可先有限截断，因为右边只用更小的法向距离。故
$$
              \sum_{t\ge s} t^2 C(t,0)
                             =o(b_s^4m^2\chi).                     \tag{8}
$$
在 (1) 的每对位置中间作反射 Cauchy，以两侧轴向自配对和的一半控制。轴向自配对在 $t\ge s$ 不增。$|z|_\infty\in[L,2L)$ 的粗格位置至多 $C(L/s)^3$ 个，在 $L\ge4s$ 用 (8) 的 $[L/4,L/2]$ 区间支付，二进求和只损固定重数。靠近的有限多档用 (6)。于是得 (1)，因为 $m^2\chi=m^4/(hm)$。全格位置将计数上界改为 $C L^3$ 即可。
