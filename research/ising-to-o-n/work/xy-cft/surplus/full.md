# 所有半径的易轴两种尺度

**原格推导，待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$。零场及齐次场均取自由穷竭，沿用[混合场压强](record.md)的 $a_s,b_s,g_s,H_s,\Gamma_s$ 和两场 $hX_i+\lambda\cos2\theta_i$。下文**无需 W**。强轴自发磁化 $m_+(\lambda)$ 用[先穷竭再撤一次场](order.md)的次序。

## 结论

对任意固定紧区间 $I\subset(0,\infty)$，
$$
          \boxed{\quad m_+(\lambda)\asymp_I a_s
                      \qquad(\lambda\Gamma_s\in I).\quad}           \tag{1}
$$
若 $h,\lambda\ge0$ 且 $h/H_s+\lambda\Gamma_s\in I$，有
$$
 \boxed{\begin{aligned}
       U(h,\lambda)&\asymp_I b_s,\qquad
       p(h,\lambda)\asymp_I s^{-3},\\
       \chi_Y(h,\lambda)&\asymp_I s^3 g_s,\qquad
       m_Y(h,\lambda)\asymp_I 1/s .
 \end{aligned}}                                                     \tag{2}
$$
$Y=\sin\theta$，$\chi_Y,m_Y$ 分别为[弱轴的横核行和、指数质量](mass.md#全格)。$h>0$ 时还总有 $m(h,\lambda)\asymp_I a_s$。上述比较对全部充分大半径一致，未断言精确指数存在。

## 全尺度输入

由[同盒四阶亏损](../aperture/drift.md#结论)、[真二荷区间增长](../aperture/interval.md#只给普通盒和)和[全尺度单位 (1)–(2)](../operator/field.md#全尺度单位)，存在固定 $1/2<\alpha<\beta_0<3/4$，当 $1\le t\le s$，
$$
      c(s/t)^\alpha\le a_t/a_s\le C(s/t)^{\beta_0},\qquad
                 1\le b_t/b_s\le C(s/t)^{2\beta_0} .                \tag{3}
$$
特别 $s^3 b_s^2$ 与真二荷盒和同阶，全部二进半径的二荷历史落差在某个固定正指数上都有界。只用这些估计及该文的齐次一次场结论即可取得[纪录混合场上界 (1)](record.md#结论)，因而对任意固定 $A$，
$$
 \begin{gathered}
      0\le h\le A H_s,\qquad 0\le\lambda\le A/\Gamma_s
             \quad\Longrightarrow\\
      m(h,\lambda)\lesssim_A a_s,\qquad
      U(h,\lambda)\lesssim_A b_s,\qquad p(h,\lambda)\lesssim_A s^{-3}.
                                                                    \tag{4}
 \end{gathered}
$$
从二进返回任意半径只用 (3) 的固定倍率比较。同一处的两种下界已给 (2) 的第一行。

## 盒熵与强轴

给出[高阶响应](moment.md)、[远处起伏](spread.md)和[强轴自然剂量](strong.md)中去掉 W 的全部尺度输入。首先[分盒一次磁化的平方 (2)](../pulse/entropy.md#分盒一次磁化的平方)仍有某个固定严格正余幂。该证明对零场的一次压强只要求
$$
             t^3 p(v H_t,0)\lesssim v^{q_1}+v^{q_2}
                        \quad(v\ge0),\qquad 1<q_1<q_2<2 .
$$
取 $q_1=3/(3-\alpha),q_2=3/(3-\beta_0)$。在 $vH_t$ 不大于固定常数时用[一次场的倍率界 (2)](../operator/field.md#全尺度单位)，较大时由 $p(w,0)\le w$ 及 $t^3 H_t^{q_2}\lesssim1$ 即得。其余棋盘、分量协方差及高斯改权均为有限图估计。

由 (4)，混合场的单位点熵至多为 $C_A/s^3$。故边长 $5t$ 的测试给同号二点均值至多为 $C(t/s)^\gamma g_t$，其中某个 $\gamma>0$。按[反射差分到点态](../pulse/entropy.md#从均值到点态)及[两个初值 (3)](spread.md#两个初值)，有
$$
 \begin{aligned}
   \langle z_0\bar z_x\rangle_{h,\lambda}
           &\lesssim_A g_{\min(s,1\vee |x|)},\\
   \langle z_0 z_x\rangle_{h,\lambda}
           &\lesssim_{A,c} (t/s)^\theta g_t\qquad(ct\le |x|\le2t).
 \end{aligned}                                                       \tag{5}
$$
此时差分证明的同尺度比较只需 (3)，点积核盒内均值用 $2\beta_0<3$，$\theta>0$ 固定。以下分别列出其余代换。

* [高阶响应 (1)](moment.md#结论)及其两种不同尺度的普通窗用 (5) 配对。(3) 给 $H_s\lesssim H_t$ 和 $1/\Gamma_s\lesssim1/\Gamma_t$，按 $W_w/b_t$ 增场仍可用 (4)、(5) 于 $t$，故带根的对数费用保持。其余部分只用条件 Ising 和振幅格条件。
* 在[双份内积](spread.md#双份内积)中，所需的零场三点下界在每档由[合格壳三点](../../embedding/association/harmonic-bridge.md#结论)给出。原来的 $q$ 现在取 $2\beta_0$，仍有 $q<q'<3/2$。四普通腿近对求和中 $g_r/g_t\lesssim(t/r)^{q'}$ 一致成立，$H_r^*\lesssim H_t^*+\log(t/r)$ 也由 (3)。因此[近对吸收至远盒比较 (9)–(11)](spread.md#收回近对)全部成立，所得远处幂 $p_*>q$。
* [有限响应的场](strong.md#有限响应的场)所用远盒下界为 $c g_R$，由零场的[合格壳位置比较](../../embedding/association/harmonic-bridge.md#结论)给出。$g_R/g_s\gtrsim(s/R)^q$，仍胜过 $p_*$。故若 $\sum_i L(2i)\le C_*m\Gamma_s$，$0<h\le H_s,\ \lambda\le A/\Gamma_s$，仍必有 $m(h,\lambda)\gtrsim_{A,C_*}a_s$。
* 在[去掉响应条件](strong.md#去掉响应条件)时取 $s_j=2^{k j}$，$k$ 为充分大的固定数。由 (3)，$\Gamma_{s_{j+1}}/\Gamma_{s_j}\gtrsim 2^{(3-2\beta_0)k}$，可使其至少二，且仍有统一上界。$a_{s_j}/a_{s_{j+1}}$ 同样有界。[无条件强轴下幂](order.md#结论)给 $m_+(1/\Gamma_{s_j})\ge C_0^{-j}$。于是同一积分和迭代证明 (1)。回到 $\lambda\Gamma_s\in I$ 只用固定倍率比较，$k$ 及移动的档数按 $I$ 固定。若 $h>0$，在 $h/H_s$ 有正下界时用一次场下界，否则用 (1) 和单调性，完成强轴断言。

## 弱轴的直接估计

对 $l=\min(s,1\vee|x|)$，有
$$
 \begin{aligned}
       K_{h,\lambda}(0,x)=\langle Y_0 Y_x\rangle_{h,\lambda}
           &\le C_I g_l e^{-c_I |x|/s},\\
       K_{h,\lambda}(0,x)&\ge c_I g_l\qquad (|x|\le c_I s).
 \end{aligned}                                                       \tag{6}
$$
给定横振幅后纵号的配分比随纵振幅增加，故横核随两场均不增。第一行在 $h/H_s$ 有正下界时，撤二次场，再用[齐次场的指数质量](../operator/uniform.md#结论)及轴转移收缩。具体地，沿最大坐标作反射，轴距 $d\ge2s$ 的谱积分先留出 $s$ 步，该处值至多 $C g_s$。余下步数的指数由横质量下界给出，因任意正的轴谱质量都给相应的轴序列下界。

若 $\lambda\Gamma_s$ 有正下界，可先撤一次场。按 (3) 取 $r\asymp_I s$ 使 $1/\Gamma_r\le\lambda$。在有限自由盒，[指定路的改权 (6)](../pulse/alltime.md#一条指定的实路)为有限图等式，给
$$
        K_{0,\lambda}(0,x)\le
                   \int e^{-\sum_i T_i/\Gamma_r}\,d\mu_{0x,0}.
$$
这里右侧是无场真实横路。$|x|\ge C_I s$ 时在两端间取厚度为 $\lfloor |x|/2\rfloor$ 的完整壳，由[全尺度短时下尾 (1)](../screening/collar.md#两个命中事件)，两端分居两侧，故上式至多为 $e^{-c|x|/r}$ 乘原横核。送自由穷竭得到第一行。较近时用零场上盖即可。

第二行在 $x\ne0$ 时由 (5) 和零场点积的固定倍率位置比较，两种复二点之差是 $2 K_{h,\lambda}$。同点时直接用 (4)。按格壳求和即给 $\chi_Y$ 的两侧界和 $m_Y$ 的下界，反向仍由[轴谱对数凸](mass.md#全格)外推。因此 (2) 成立。这里没有用强轴自发磁化的下界来控制弱轴。
