# 同时换回各自单位下的点磁矩

**研究推导，待复核。** 取[多个远标记](many.md)的 $Q,p,x,d$ 和位置、半径。采用[有限频率的通道](../leaf/report.md#通道的取法)、中央空格及[全阶字母恢复](../leaf/return.md)，仍假定基点漂移 $F\equiv0$。本页可先定磁表倍率 $B$，再选报告倍率 $b$ 为其充分大的整数次幂。令 $L_0$ 为位置记录 $(x_i,r_i)$ 的[复杂度](network.md#记录不同尺度之间的空隙)，此处没有标记链。假设
$$
                     L_0\le A\mathscr L,\qquad r_i\ge d^A .
$$
允许将间距条件减到 $|x_i-x_j|_\infty\ge(r_i+r_j)/3$，在[末端报告圈](ring.md)取的各盒仍有充分余量。

## 参照的解析表

沿固定柱坐标的直线 $\theta\mapsto\theta x$ 取[由柱归一的解析控制 (1)](../transport/order.md#用柱归一磁响应)，记终表为 $\mathcal Z(x)$。在所需任一固定 $X_\eta$ 中取足够小的正参数间距，由[控制的幂级数](flow.md#一次损失的幂级数)在 $x=0$ 附近全纯。其初项是 $Z(Q)$，全部固定阶恰为[驻定的形式磁表](../leaf/formal.md#结论)，因为 $F$ 在每个方向的所有阶均为零。于是
$$
           \nu_x=q^\#_{\mathcal Z(x)}
                      \quad\text{在每个有限柱的全部 Taylor 系数上}.
                                                                    \tag{1}
$$
确实按[驻定时的逐弧辨认](../transport/order.md#判据)，形式磁表给同一柱路径，故满足上述控制方程，再用[全阶辨认](../leaf/return.md#结论)。这里只在零附近的同一个复开球中对各固定柱取等式。无需对 $q^\#$ 作条件概率运算或在实参数上同时保持正性。下文 $y$ 表此开球的独立复参数，$\widehat h(y)$ 表 $\mathcal Z(y)$ 的磁维数。其每个实际尺度的纯磁词读作各腿乘 $r_i^{\widehat h(y)}$，所得函数记为 $\widehat G(y)$。保护用的球半径可由 $r_i$ 减到共同小常数乘 $r_i$，另依磁维数补回单位。这些换算、伸缩及切口关系逐坐标在整个小球成立，因全阶在原点相同。同样有同色二点为 $|x_i-x_j|^{-2\widehat h(y)}$ 的磁核，须另乘单位。

设 $G^p$ 为[多盒式 (2)](ring.md#结论)中各腿用自己单位的当前原格或另一不动场磁矩。则对任意预定 $M$，
$$
 \boxed{\qquad
                       |G^p-\widehat G(x)|\le C_{A,M}d^M .
       \qquad}                                                      \tag{2}
$$
覆盖每批允许随 $d$ 增长的点数。这里 $\mathcal Z$ 的初点为 $Q$，尚未使用两份现实不动场位于同一解析叶上。

## 多处同时放大时的空隙代价

取[局部图](../leaf/slot.md#局部图的代价) $I_i$，各自放大平移到 $x_i'+t_iQ_u$ 内，$|x_i'-x_i|\le c r_i$，尺度 $t_i$ 在 $c r_i$ 以下且与 $r_i$ 可比，$c>0$ 充分小，全部盒互离。对位置总直径固定时，
$$
       \Omega\left(\bigcup_i[t_i,x_i']I_i\right)
                   \le \sum_i\Omega_2(I_i)+C(L_0+n) .             \tag{3}
$$
这里 $\Omega_2$ 是局部图中把积分上限取二的并球体积代价。确实在半径参数 $s$ 上，对 $t_i>s$ 的那些局部图单独求和，其每项由缩放在 $\Omega_2(I_i)$ 中计过。余下 $t_i\le s$ 的所有球的并被 $r_i\le C s$ 时 $B(x_i,C s)$ 之并覆盖。将 $s$ 换成 $C s$ 只付固定倍，整体直径以上的部分至多付常数乘 $1+\log^+(D'/D)$，其中 $D$ 为旧记录的直径或最大半径，$D'$ 为新图的相应量，两者有 $D'\le C D$。若有空图，可直接略去对应位置。故一组局部图测度的联合配对至多为
$$
                 C e^{C(L_0+n)}\prod_i\|I_i\|_{\mathcal B}.
$$
这里配对用 $\mathcal Z(y)$ 的共同界，并可把各局部图换成总变差按同一局部权积分的测度。没有对每一处分别付 $r_i^{-C\eta}$。


## 参照标记的共同主项

写 $I(y)=\sum_c m(c)U_c(\mathcal Z(y))$ 为[局部字母解](../leaf/report.md#整个局部核的隐函数)给出的双色局部图，$l(y)=l_{\mathcal Z(y)}I(y)$ 为[第一磁腿系数](../leaf/slot.md#第一磁腿的标量)，$l(0)=l>0$。取 $s/S=b^{-k_*}$ 和相应 $N_i,v_i$，写 $\tilde x_i=(s/S)v_i$。定义
$$
             \beta_i(y)=N_i^{h-\widehat h(y)}l(y)/l .
$$
在 $|y|\le \mathscr L^{-2}$ 上，这些因子模至多二，取 $d$ 充分小即可，门槛可依赖 $D_*$。这里及以下 $\mathscr L^{-2}$ 可先乘一个小常数。记
$$
                    P(y)=q^\#_{\mathcal Z(y)}
                                  \left(\prod_i\widehat m_i\right).
$$
则在该球上有常数 $\sigma>0$ 使
$$
       \left| P(y)-\Big(\prod_i\beta_i(y)\Big)\widehat G(y)\right|
                   \le e^{C(L_0+n)}\sum_i N_i^{-\sigma}.           \tag{4}
$$
$C,\sigma$ 与 $k,D_*$ 无关。

确实每个 $i$ 取 $j_i$ 使 $B^{j_i}\asymp c N_i$，令 $t_i=B^{j_i}s/S$。取 $c$ 足够小，使[低磁替换 (5)](../leaf/slot.md#第一磁腿的标量)每次在以 $t_i$ 为单位的规定空位仍能容纳，其余局部图及禁入空隙都在外部。对 $P(y)$ 所用[整盒配对 (6)](../leaf/report.md#全纯整盒读数与两类相容性)，每个 $\widehat m_i$ 可换成以 $\tilde x_i,t_i$ 为位置和尺度的局部图
$$
       \frac{N_i^h}{l}
          \left(B^{-j_i\widehat h(y)}l(y)\varphi^{\alpha_i}
                         + S_{j_i}(\mathcal Z(y)) I^{\alpha_i}(y)\right).
$$
等式在每个 $d$ 及有限几何逐坐标由形式恒等及全纯性成立。第一项在共同尺度即是 $\beta_i(y)$ 乘 $r_i^{\widehat h(y)}\phi^{\alpha_i}(\tilde x_i)$，局部图代价有共同上盖。第二项代价按[压缩余量 (3)](../leaf/slot.md#只在内端加链)至多 $C N_i^{-2\sigma}$，因 $\Gamma_h$ 在 $B^{h+2\sigma}$。用 (3) 及乘积望远镜即得 (4) 在 $\tilde x_i$ 的版本。

从 $\tilde x_i$ 移到 $x_i$ 仍有这种上盖。为证，取 $\lambda=C_1 s/S$，使 $(\tilde x_i-x_i)/\lambda$ 在 $Q_u$ 的固定小内盒，$C_1$ 固定充分大。局部图
$$
                  J=\phi^\alpha((\tilde x_i-x_i)/\lambda)
                                           -\phi^\alpha(0)
$$
的两项均有共同代价，只需各自取固定的小保护半径。它在 $l_{\mathcal Z(y)}$ 上的投影严格为零。确实以 $B^{-m}$ 缩小后与远处同色磁点配对，再乘 $B^{m\widehat h(y)}$，由二点律两项相减趋零。由低磁替换，余项也趋零，因为缩小复参数球后 $\operatorname{Re}\widehat h(y)<h+\sigma$。主项系数乘一个非零二点，故系数为零。在 $B^j\lambda\asymp c r_i$ 用同一替换算子，乘 $(r_i/\lambda)^{\widehat h(y)}$ 给局部代价 $C N_i^{-\sigma}$。再用 (3) 证明 (4)。这样没有对增长点数的普通磁核另索取导数上界。

## 高阶代入与两点定标

(4) 及同一并置估计给 $\sup_{|y|\le \mathscr L^{-2}}|P(y)|\le e^{C(L_0+n)}$。由 (1)，在这个半径上沿 $y=t x/d$ 用 Cauchy 估计，可得
$$
 \left| P(x)-\left[\nu\left(\prod_i\widehat m_i\right)\right]_k(d)\right|
                \le C e^{C(L_0+n)}(C\mathscr L^2 d)^{k+1}.
$$
因此可先取 $k$ 充分大，再取 $D_*$ 充分大，使此费用、(4) 余项和[归一远标记 (1)](many.md)的误差都优于任一预定幂。由[真壁多盒式 (2)](ring.md#结论)，可在同样精度下得到
$$
           \left|\Big(\prod_i a_i\Big) G^p
                          -\Big(\prod_i\beta_i(x)\Big)\widehat G(x)\right|
                                             \le C_{A,N}d^N         \tag{5}
$$
对预定任意大 $N$。实际撤窗的时间尾在 $M(t)/\mathscr L\to\infty$ 下足够小。不动场不涉及该项。

对每处同时另做一份按 $r_i$ 单位的同色单位距二点，位置可取 $0,r_i e_1$，用同一份 $s$。两份磁矩都恰为一，故 (5) 给 $a_i^2-\beta_i(x)^2=O(d^N)$。因两者均为正且有共同下界，得 $a_i-\beta_i(x)=O(d^N)$。模板选择和所有目标幂可一次覆盖这些二点。由 $|G^p|+|\widehat G(x)|\le e^{C(L_0+n)}$，除去全部 $a_i$ 的费用至多另付 $e^{C'(L_0+n)}$，这个常数与所选 $N$ 无关。取 $N$ 充分大即得 (2)。
