# 只扣双前缀的圆周半径与一枚返根误差

**研究推导，待复核。** 用[两枚近端](../replica/retreat.md#目标与缺口)中 $N=3$ 的假设与符号。三维最近邻零场球面，偶周期磁化率端点，W，磁盒和上指数二，$r\ll t\ll s$，$s g_s/(r g_r)\to1$，$c_t/c_r$ 有正下界。先送热力学体积。$W=\sqrt{g_t}h_s$，$P_i=\sqrt{g_t}\tau_i h_r$，$p_i=\sqrt{g_t}\tau_i h_{\eta t}$，固定小二进数 $\eta>0$。取固定非负光滑窗 $v$，支在 $Q_{1/10}$ 内。$Q_l=[-l,l]^3$。

## 可见读数的积分

在真实普通桥 $\gamma:W\to W$ 上用实际时间 $T_i$，再在末图 $1-T$ 重抽一根实轴 $Y=\sqrt2\,s^2$，记联合测度为 $\widehat\mu_{WW}$。取固定大二进数 $D$，按首出切口在 $tQ_D$ 内分成极大连续段 $I$，记每段在各点的时间为 $T_i^I$。令
$$
 \begin{aligned}
    L_I&=\frac1{t^3 b_t}\sum_i v(i/t)T_i^I,\qquad
    \rho_i^I=1-T_i^I-Y_i^2/2,\\
    V_i^I&=[z_i\bar z_{P_i}]_{\rho^I,tQ_1},\qquad
    A_I^*=\frac1{t^3u_4(t)}
               \sum_i v(i/t)T_i^I\,Y_iY_{p_i}V_i^I .
 \end{aligned}
$$
方括号为平方半径 $\rho^I$ 的自由圆周图，$z=s^1+\mathrm i s^3$。此处只用 $tQ_1$ 的 $Y$。$\eta$ 取小到使全部内窗落在其中。$\rho^I$ 保留另外各段的时间，在盒内可能严格大于真实圆周平方半径。

另取非负光滑窗 $w$，支在 $1<|x|<4$，在 $2\le |x|\le3$ 有正下界。固定 $\delta>0$。若 $I$ 经过 $tQ_{1/2}$，要求从两端分别读至首次进入该小盒以前，都有
$$
                    \frac1{t^3b_t}\sum_j w(j/t)T_j^{\rm 端段}
                                     \ge\delta .                    \tag{1}
$$
令 $J_I$ 是通过这两项要求的指示，否则取零。于是
$$
     \boxed{\qquad
         \int\sum_I J_I A_I^*\,d\widehat\mu_{WW}
                         \le \|\nu_4^{WW}\|+o(1).
             \qquad}                                                \tag{2}
$$
这里固定 $D,\eta,\delta$ 后送格距，$\nu_4^{WW}$ 取所引前缀页的单位，即每个位置 $i$ 用
$v(i/t)/(t^3u_4(t))$ 乘四根指定臂 $iW,iW,ip_i,iP_i$。下面只估计一次积分，不对虚设半径下的量作二阶支配。

## 一次圆周比较

在 (2) 的积分左端用 $T_i^I$ 取一枚标记，按[实际时间的分段](../traceaxis/active.md#普通链的绝对时间)向两端各读到首次出 $tQ_D$，两枚活动端记为 $a,b$，均不付落脚点时间。两段合起来正是 $I$。先扣 $T^I$，在这张图上给出全部 $Y$，于是圆周图在全图上的平方半径就是 $\rho^I$。未读两臂在这张角图上的剩余权为
$$
                 Q_{ab}=\tfrac12[z_a z_b\bar z_W^2]_{\rho^I}.
$$
确实两臂取平面方向的实际时间，未用的实轴在切开两臂时不变。也可先做固定 $Y$ 的平面图时间展开，再对 $Y$ 积分恢复原图。$Q_{ab}$ 及 $V_i^I$ 不看 $Y$ 的符号，因此可以先将 $Y_iY_{p_i}$ 平均为非负的条件 Ising 二点。

把 $V_i^I$ 放大到同半径的全圆周图，应用 Ginibre 得
$$
  Q_{ab} V_i^I
     \le\tfrac14\left[
       z_a z_b z_i\bar z_{P_i}\bar z_W^2+
       z_a z_b\bar z_i z_{P_i}\bar z_W^2
                \right]_{\rho^I}.                                  \tag{3}
$$
这一步只用角的余弦间正关联。将 $Y_iY_{p_i}$ 放回，按实色展开。两项各有两种让 $i,P_i$ 相接的分派，合计系数一，正是 $\nu_4^{WW}$ 的对应部分。其余两类如下。

* 第一项中若 $a$ 或 $b$ 接到 $P_i$，则还原了先走出大盒再到达 $P_i$ 的一条近臂。其总量至多为 $\nu_4^{WW}(E_P(D))$ 的常数倍。可只要求走出 $tQ_1$。由[四臂前缀支配及最内臂不逃逸](../replica/retreat.md#四条前缀)趋零。
* 第二项中若 $a$ 或 $b$ 接回 $i$，则对应该侧已读前缀又回到原根，形成从 $i$ 到 $i$ 的一条普通桥。另三根桥为 $iW,ip_i,P_i W$。由 (1)，这条返根桥本身在 $w$ 上至少有 $\delta$ 的时间。

两种接法的已读部分都能从所得各根普通桥按首次出盒恢复。因而可在重接后直接放宽路径限制，只付固定种分派，不按途中返盒次数收费。

## 返根桥上再取一点

在返根桥上用 $w$ 取一次实际时间，除以 $\delta$。在 $j$ 处切开，第二类余项因此至多为
$$
  \frac C{\delta\, t^6u_4(t)b_t}
       \sum_{i,j} v(i/t) w(j/t)
          \Pi(ij,ji,iW,ip_i,P_iW).
$$
这里 $i,j$ 互离，$j$ 与 $p_i,P_i$ 都有正比 $t$ 的间隙。记
$$
 \begin{aligned}
   H &=z_i^2\bar z_j^2,\qquad
   B=z_i^4\bar z_j^2,\qquad a_0=g_t/g_r,\\
   M(L,R)&=\langle B\bar z_L\bar z_R\rangle,\qquad
   N(L)=\langle H z_{P_i}\bar z_L\rangle .
 \end{aligned}
$$
上述指定配对是 $\langle B z_{P_i}\bar z_{p_i}\bar z_W^2\rangle$ 的一个非负项。以下证明
$$
     M(W,W)+M(p_i,W)\lesssim_\eta u_4(t)b_t,\qquad
     N(W)+N(p_i)\lesssim_\eta a_0 b_t^2 .                           \tag{4}
$$
于是将[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)用于这枚五对词和 $H$，冻结共同的 $z_i^2\bar z_j^2$。选中的 $z_{P_i}$ 只能和 $\bar z_{p_i}$ 或一枚 $\bar z_W$ 一起移走。故
$$
 \langle B z_{P_i}\bar z_{p_i}\bar z_W^2\rangle\langle H\rangle
       \lesssim M(W,W)N(p_i)+M(p_i,W)N(W).
$$
对窗可直接用[带正窗的交换](tower.md#给反射词加一根中间尺度的磁腿)，也可逐个位置交换再求和。因 $\langle H\rangle\asymp b_t^2$，返根余项至多为 $C_{\eta,\delta} a_0=o(1)$。在交换中保留了完整的 $j$ 处二荷，若改用两枚普通点上界会丢掉 $b_t/g_t$。

为证 (4)，取一枚 $t$ 级非负普通磁窗 $h$，支在两根的同一侧，有正体积且离 $i,j$ 都有固定正间隙。由[真四荷的磁投影](../replica/doublefusion.md#结论)和[二荷融合](../replica/fusion.md)，
$$
            M(h,h)\asymp u_4(t)b_t .
$$
确实两处各换成对应的 Wick 幂，普通腿都须接到 $i$，所得系数严格为正。若需避免两普通腿同位，可在 $h$ 内先取两片互离小窗作下界。上界将普通侧与高荷分开作反射即可。

$B\bar z_h$ 和 $B\bar z_{p_i}$ 的均值为零，在包住支撑的 $t$ 级六面上的反射范数至多为 $C_\eta u_4(t)b_t$。用[分离标签上界](../replica/completion.md#结论)逐点积分，两处普通点在反射后也有正间隙。$H z_{P_i}$ 同样均值为零，六面反射范数至多为 $C a_0 b_t^2$。这里 $P_i$ 与自身根同号，反射平方中两枚小窗各赢一份 $a_0$，即[同号小窗上界](angular.md#异胞的两次标记)。同一上界直接给 (4) 中的 $N(p_i)$。

由[六面传播](../../continuity/prediction.md#结论)，到 $W$ 前的镜面再得 $\sqrt{t/s}$，正好抵消普通窗 $W$ 的 $O(\sqrt{g_t/g_s})$ 费用。故 $N(W),M(p_i,W),M(h,W)$ 均有 (4) 中所需的界。最后固定 $z_i^4,\bar z_j^2$ 的标签，剩余两枚反腿的同号源由[平面实稳定性](../../continuity/cone-source.md#两个独立荷源及定向作用)仍给实根二次式。因而
$$
                        M(W,W)M(h,h)\le M(h,W)^2 .
$$
这证明 (4)，也完成 (2)。
