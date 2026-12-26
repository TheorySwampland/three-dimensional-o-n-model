# 一次正场压强的小量门槛

**条件定理，研究推导待复核。** 三维零场自由 XY，$\beta_\chi$，取同一条[磁共形子列 M](template.md)，$1/2<\Delta<1$，及标准柱曲率一致有界。给定有限的预测次数上界 $p_0\ge0$。有常数 $\epsilon_0>0$ 使下述条件排除本列所有次数不超过 $p_0$、满足成对因式分解的磁不可见点。压强和剂量取[有限自由环](pressure.md#正场屏蔽无需内部反射偶性)的约定。
$$
   \boxed{\qquad
    \text{每个固定 }0<u\le1/1024\text{ 都有某个 }t_u>0
       \text{ 使 }\limsup_{a\to0}
        \mathcal P_{L(\lfloor u/a\rfloor)}(t_u)<\epsilon_0 .
          \qquad}                                                   \tag{1}
$$
特别在全格距上，**一个固定剂量** $t$ 的 $\limsup_{R\to\infty}\mathcal P_{L(R)}(t)<\epsilon_0$ 足够。这里只须小于正门槛，不要求压强趋零。对一般子列只检验一个物理半径而不控制其它比例，尚未给出同样的统一门槛。

## 在一张镜面取最大值

设 $A_a$ 的支撑半径为 $o(1/a)$，满足[预测界 (1)](pressure.md#沿同一子列使用点插入空间)，次数至多 $p_0$。取共同互离极限，假定对任意互离磁词 $F$ 及任意正镜距的镜像 $A'$ 有
$$
              [A F]=0,\qquad [A A' F]=[A A'][F].                   \tag{2}
$$
只用同一个镜面方向。要所有正镜距是为了下面重标，实际用到的零能量点和与磁场处处交换的中心化热标自动满足这一要求。

反设其反射范数 $\tau_h(A)$ 非零。仿[固定精度的重新定标](../../../ising-to-o-n/work/xy-cft/stress/threshold.md#一个统一大小的反例)，取 $p=p_0+1$，以 $h$ 最大化 $s^p\tau_s(A)$ 于 $0<s\le1$。近零有 $C_A s^{-p_0}$ 的上界，故可取到且 $h>0$。令 $Z=A/\tau_h(A)$。有
$$
   \tau_h(Z)=1,\qquad \tau_s(Z)\le(h/s)^p,\qquad
           \limsup_a m_{\lfloor s/a\rfloor}(Z_a)\le C(h/s)^p
                     \qquad(0<s\le h).                             \tag{3}
$$
最后一式由[单镜传递 (11)](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md#任意幂的传递)取 $p+1$ 次，起步在 $r\ll s$ 仍用可依赖 $A,h$ 的 $C_{A,h}r^{-p_0}$。先送格距，再送 $r\downarrow0$，初始项消去，$C$ 与该份插入及 $h$ 都无关。

在 $u=h/1024$ 做[内外换权](../../../ising-to-o-n/work/xy-cft/stress/press.md#单磁不可见和双磁因式分解)。$Z,Z'$ 在 $0,2h e_i$。原式的 $f,g,\rho,d$ 在上确界内只需固定比例的切口常数及两个点距各自最近记录的一小份固定比例预测。因此 (3) 使这些常数只依赖 $p_0$ 和标准柱比较常数。更具体地，$f$ 取 $Z$ 的 $u/100$ 层预测并切其四倍盒，$g$ 取 $Z'$ 的同一半径预测并切其四倍盒。其它切口仍按原文使用。固定物理 $u$ 和每个固定 $t_u$ 的指数矩极限由 M 及同色 Wick 传递，这一步无需对 $t_u$ 或 $u$ 一致的收敛速度。

令 $E_w$ 表接上外端后的带场律，$D_w=E_w[d\rho]\ge1$。按 (2) 有 $E_w[f\rho]\to0$ 且 $E_w[fg]=D_w+o(1)$，因为 $[Z Z']=1$。由 $E_w\rho\ge c>0$，先用[任意内部表示的协方差 (3)](pressure.md#正场屏蔽无需内部反射偶性)估计 $E_w f$，再估计 $E_w[fg]$，得
$$
                 1\le C_0\limsup_a
                       \sqrt{e^{2\mathcal P_{L(\lfloor u/a\rfloor)}(t_u)}-1}.
$$
$C_0$ 与 $A,h,t_u$ 都无关。取 $C_0\sqrt{e^{2\epsilon_0}-1}<1$ 即矛盾。

## 应用

* 加入磁应力四点 $B>0$，取 $p_0=2$。中心化通量零能量点都满足 (2)，故[原流分解](extension.md)中 $R=0$。实际原流即维二几何初级，[两枚真流读回应力](joint.md)，其平移质量谱为精确常密度。若有[热形变条件](common.md)，则热标的零能量分量也消失。[热预测信号](../thermal/signal.md)等价于非零的热磁及热流三点，并给每个非零非负紧支温窗在所有有旋方向的严格一阶导数。这里都不要求磁投影取等。
* 不取 $B>0$，只取热形变条件。若热磁响应全无，则热标由[处处交换](rigidity.md)满足 (2)。故 (1) 和热预测信号已经给出一阶两磁腿见证。此时仅据压强尚未推出原流是磁初级。
* 全格距 M、$B>0$、标准柱曲率有界时，可用[原流法向二点余量](../../../ising-to-o-n/work/xy-cft/smoothing/remainder.md#两种二点余量) $\delta$ 或 $\delta_2$ 的**正小量门槛**代替第一条的 (1)。实际上[有限带配准及空带估计](../../../ising-to-o-n/work/xy-cft/smoothing/remainder.md#传回空带)给
  $$
       \limsup_R\mathcal P_{L(R)}(t)
          \le C_\zeta\left(N^{-1+\zeta}+N^2\sqrt\delta\right),
                       \qquad t\ge 2N^{3-\Delta},\quad0<\zeta<1 .
  $$
  该式用到有限环时，如[带孔版本](../../../ising-to-o-n/work/xy-cft/stress/press.md#一项零场充分条件)所述，局部误差的单镜和自由盒预测仍在原满格零场及完整小盒取得。再按混合压强上界乘固定常数即可。先固定 $N$ 充分大，再要求 $\delta$ 小于相应固定正数。得到几何初级律后，$\delta$ 仍可能只记录另一份维二几何初级的范数，未由小量推出磁投影相等。
