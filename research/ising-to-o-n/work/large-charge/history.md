# 按访问顺序插值给出的临界横向质量幂次增益

取三维最近邻铁磁 XY，$\beta=\beta_\chi$，有限盒均用自由边界，参考测度为各点 Haar 概率的乘积。全格量用自由穷竭。加齐次纵场 $h>0$，指数项为 $h\sum_i\cos\theta_i$，写
$$
 M=M(h)=\langle\cos\theta_0\rangle_h,\qquad
 \chi=\chi_T(h)=M/h,\qquad K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,
 \qquad m=m_T(h)=\sup\{s\ge0:\sum_x e^{s|x_1|}K_h(x)<\infty\}.
$$

## 结果

存在只依赖临界模型的 $c>0$，使充分小的 $h>0$ 满足
$$
 \boxed{\quad\chi m\ \ge\
       \frac{c}{M^{2/7}[\log(2/M)]^{4/7}} .\quad}                         \tag{1}
$$
因此在整个临界点都有 $\chi m\to\infty$。这同时处理了[线性密度论证](density.md)留出的 $G(r e_1)\asymp1/r$ 分支。由[正场屏蔽 (4)](../lee/screen.md)，缩小 $c$ 后还有
$$
 g_{\beta_\chi}(\mu)\le hM/6
 \quad\text{当}\quad
 |\mu|\le c\,h\,M^{-9/7}[\log(2/M)]^{-4/7}.                            \tag{2}
$$
这里 $g_{\beta_\chi}$ 按[纯虚偏移压强](../lee/potential.md)定义，横截面为题设自由方盒，先取长柱极限再取所有截面的上确界。

证明使用两个温度。产生轨迹的温度始终是 $\beta_\chi$。只在读出零场二点函数时降低耦合，以在可指定的距离内同时获得大单层磁化率和可控的边界误差。插值按轨迹的真实访问顺序作出，保留每一步**当时**的二点函数。这使同一条轨迹的条件终点概率可以重复使用。

## 有限尺度的参照图

令 $Q_r=[-r,r]^3\cap\mathbb Z^3$。对每个充分大的整数 $R$，可选 $\beta_*\in[c_0,\beta_\chi)$，使 $D=\lceil C_0 R\log(2R)\rceil$ 时有
$$
 Y_{R,D}:=\sum_{y_1=0,\ |y|_\infty\le R} G_{\beta_*,Q_D}(0,y)
       \ge c\sqrt R .                                                    \tag{3}
$$
$G$ 总表示**零场点积**。$c_0,c,C_0$ 均与 $R$ 无关。

具体地，对支撑在 $Q_R$ 的 $0\le t_x\le1$，在边 $uv$ 上用 $\alpha\sqrt{t_u t_v}$，记该图的点积乘 $\sqrt{t_a t_b}$ 为 $F_t(a,b)$。取
$$
 P_R(\alpha)=\min_t\left[1-t_0+
          \frac{\alpha}{2}\sum_{u\sim v} F_t(0,u)(1-t_v)\right]
$$
（有向相邻对）。最小化在紧立方体上，故 $P_R$ 连续，$P_R(0)=0$。由[镜面折叠 (6)–(8)](../sector/fold.md)，$P_R(\beta_\chi)\ge1$。事实上若某一组参数使括号小于一，则带参数 Simon 递推移项后给指数衰减，与临界自由磁化率发散矛盾。取 $\beta_*$ 使 $P_R(\beta_*)=1/2$。只取 $t_0=1$ 其余为零给 $P_R(\alpha)\le3\alpha$，故 $\beta_*\ge1/6$。最优参数的 $t_0\ge1/2$，递推移项除以 $t_0$ 后总权重为 $1-1/(2t_0)\le1/2$，每步位移至多 $R+1$。故全格参照点积 $G_*$ 满足
$$
 G_*(x)\le 2^{-\lfloor |x|_\infty/(R+1)\rfloor}.
$$

再用[同一折叠证明 (9)–(10)](../sector/fold.md)，在 $n=R$ 处把 (8) 左边的一换为 $1/2$ 即可。为说明一致性，六个面各用两份独立参数，乘积支撑在 $Q_{R-1}$，所以可用 $P_R$ 的下界。由该文 (2)、(9)，若 $\vartheta$ 是关于 $x_1=R$ 的反射，$u(k)=G_*(k e_1)$，则
$$
 \tfrac12\le12u(2R)+
 6\beta_*\sum_{x\in Q_{R-1},\,y\sim x}
       [G_*(x)-G_*(\vartheta x)]G_*(y-\vartheta y).
$$
全格滑动红外界给 $u(k)\le C/(1+k)$，故首项可吸收。在 $x_1\le R/2$ 区域最后因子至多 $u(\lfloor R/4\rfloor)$。余下区域令 $k=R-x_1$，方括号由折叠证明中的反射正梯度界至多为 $Ck u(\lfloor R/4\rfloor)/R$，镜像因子在 $k\ge2$ 时至多为 $u(k)$。每层至多 $C R^2$ 个点。写 $Y_R=\sum_{y_1=0,\ |y|_\infty\le R}G_*(y)$。逐坐标压缩给 $\sum_{Q_R}G_*\le(2R+1)Y_R$，平面内 $|y|_1=k$ 的点贡献至少 $c k u(k)$。因此
$$
 1\le C u(\lfloor R/4\rfloor) R Y_R\le C Y_R^2/R.
$$
最后一步用平面内 $|y|_1\le\lfloor R/4\rfloor$ 的点积下界。上述比较见[自由态的反射估计](../infrared/scale.md)，在所有 $\beta_*\le\beta_\chi$ 上一致。

从全格切出自由盒 $Q_D$，沿越界边逐边插值。对任意当前零场图 $J$ 用[能量协方差](../embedding/energy.md)和[复 Wick 界](../loop/overlap.md)，有
$$
 0\le\partial_{J_{zw}}G_J(i,y)\le
 \tfrac12 [G_J(i,z)G_J(w,y)+G_J(i,w)G_J(z,y)].                        \tag{4}
$$
先在大盒中插值再穷竭。对每条边用上面从原点到边的指数上界，另一因子至多一。单层和误差至多 $C R^2 D^2 2^{-\lfloor D/(R+1)\rfloor}$。取足够大的固定 $C_0$ 即得 (3)。

## 远层的预算

置 $A=1+\chi m$。先证明凡 $R$ 充分大且 $mD\le1$ 均有
$$
 \boxed{\qquad Y_{R,D}\le C (A+R^2 M^2)\, A\log(2R).\qquad}             \tag{5}
$$
固定 $h,R,D$。由[吸收过程](absorption.md)，在有限自由盒从原点出发，状态为 $(p,z)$，初值 $p\equiv1$。每步或者在 $z$ 吸收，或者只将 $p_z$ 乘一个 $[0,1]$ 因子后走到邻点。若 $m_p$ 和 $K_p$ 分别是当前耦合 $\beta_\chi p_vp_w$、场 $h p_v$ 下的磁化和横向核，终点 $Z$ 的条件律为
$$
 \Pr(Z=y\mid\text{到达当前步的历史})
 = h p_y K_p(z,y)/m_p(z),\qquad m_p(z)\le M .
$$
立即吸收的概率至少 $(1+6\beta_\chi\chi)^{-1}$。这是对每个尚存活的步骤、在决定是否停止**之前**的公式。所有时刻均保留实际历史。

令 $H(t)=\chi^{-1}\sum_{x_1\ge t}K_h(x)$。按[远层尾比证明](thin.md)，$H(t+1)/H(t)\uparrow e^{-m}$，因为平面和的反射正谱给尾函数一个非负矩表示，支撑上端由指数质量确定。取足够远的 $t>2D$，再取足够大的有限自由盒，记 $E$ 为抵达 $t$ 层且首达点 $i$ 到盒壁距离大于 $D$，停在 $i$ 也算。有
$$
 \Pr(E)\ge H(t)/2,\qquad
 \Pr(Z_1=t-k)\le C m H(t)\qquad (0\le k\le D).                         \tag{6}
$$
具体地先令 $t$ 大到在 $t-D$ 以后所有尾比至少 $e^{-2m}$，因 $mD\le1$ 得全格上界。用步数几何尾截断首达点的位置，再取盒大到有限组尾概率的近似误差小于 $m H(t)/10$，并可另要求误差小于 $H(t)/8$。所有这些选择允许依赖 $h,R$。

在首达前的步骤 $\alpha$，记出发点为 $z_\alpha$，$k_\alpha=t-(z_\alpha)_1$。仅计 $1\le k_\alpha\le D$，每步赋权 $1/k_\alpha$。若永不抵达就计至吸收。对每层的全程访问次数 $V_l$，逐步条件化有
$$
 \mathbb E V_l\le(1+6\beta_\chi\chi)\Pr(Z_1=l).
$$
故由 (6)，所计权重和期望至多 $C A\log(2D)H(t)$，这里 $h$ 小使 $\chi\ge1$。选 $W=C_1 A\log(2D)$，$C_1$ 充分大，令 $E'$ 为 $E$ 中首达前权重和至多 $W$ 的部分，则 $\Pr(E')\ge H(t)/4$。

## 逐步控制削弱损失

在 $E$ 上写 $S=\{y:y_1=t,\ |y-i|_\infty\le R\}$。首达时本层完全未削弱。于 $i+Q_D$ 中从耦合 $\beta_*$ 开始，按历史顺序将各点参数从一改成其首达时的 $p$，始终使用零场。更新 $z=z_\alpha$ 时记 $p$ 为**本步之前**的参数。若 $z$ 在小盒外无需操作。若在盒内，对每一条受影响的边 $zw$，减量至多 $\beta_* p_z p_w$。沿插值用 (4)，第一端含 $i$ 的因子均至多 $C/k_\alpha$，因为时间差至少 $k_\alpha-1$，且参照图可以增边至临界全格。另一端的因子先用 Ginibre 增边至本步之前的原大盒零场图，记后者点积为 $G_p$（耦合 $\beta_\chi p_vp_w$）。由单边下界和[零荷三角不等式](../infrared/charged.md)有
$$
 p_z p_w G_p(w,y)\le C G_p(z,w)G_p(w,y)\le C G_p(z,y).
$$
这在 $p_z p_w=0$ 时也成立。合计至多六条边，本步在贴片上造成的损失至多
$$
 \frac C{k_\alpha}\sum_{y\in S}G_p(z_\alpha,y).                       \tag{7}
$$

现在利用[零场和正场比较 (4)](../lee/phase/stop.md)。写 $\mathcal F_\alpha$ 为到达本步时的信息。在任何仍未首达的历史上，所有 $y_1=t$ 的点都满足 $p_y=1$，故对任何这样的贴片，
$$
 \begin{aligned}
 \sum_{y\in S}G_p(z_\alpha,y)
 &\le 2\sum_{y_1=t} K_p(z_\alpha,y)+(2R+1)^2 M^2\\
 &\le 2\chi\,\Pr(Z_1=t\mid\mathcal F_\alpha)+C R^2 M^2 .
 \end{aligned}                                                         \tag{8}
$$
未来贴片的位置已经从右端消失。首达时的剩余零场读数也由 (8) 控制，取该时刻和 $z=i$ 即可，因为小盒的参照耦合逐边不大于大盒当前耦合。

为在 (7) 求和时使用 (8)，对每步定义 $w_\alpha$，要求尚存活、尚未抵达、$1\le k_\alpha\le D$，且首达前累计权重计入本步后仍不超过 $W$。这些条件成立时取 $1/k_\alpha$，否则取零。该量是 $\mathcal F_\alpha$ 可测的，且每条完整轨迹上 $\sum_\alpha w_\alpha\le W$。在 $E'$ 上它覆盖 (7) 的所有损失。对概率项去掉 $E'$ 的限制，得到
$$
 \mathbb E\sum_\alpha w_\alpha\Pr(Z_1=t\mid\mathcal F_\alpha)
 =\mathbb E\left[\mathbf1_{\{Z_1=t\}}\sum_\alpha w_\alpha\right]
 \le W\Pr(Z_1=t).                                                       \tag{9}
$$
场平方项保留 $E'$，至多为 $C W R^2 M^2\Pr(E')$。首达本身只计一次，$E'$ 在首达时已经确定。由 (7)–(9) 及插值的望远镜求和，
$$
 Y_{R,D}\Pr(E')\le C(1+W)
       [\chi\Pr(Z_1=t)+R^2M^2\Pr(E')].
$$
由 (6)、$\Pr(E')\ge H(t)/4$ 及 $\log(2D)\le C\log(2R)$ 得 (5)。尤其 (9) 处理了任意多次返回同一层的情形，未将首达后的条件信息用于更早时刻的转移。

## 选择半径

临界点处 $M\to0$，$\chi\to\infty$，见[吸收过程末节](absorption.md)。[正场下界 (2)](../lee/transverse.md)还给 $M\ge c h^{1/3}$，故 $\chi\ge c M^{-2}$。令
$$
 L=\log(2/M),\qquad R=\left\lfloor M^{-8/7}L^{-2/7}\right\rfloor,\qquad
 B=M^{-2/7}L^{-4/7}.
$$
若 $mD>1$，则 $\chi m\ge c M^{-2}/(R\log(2R))\gg B$。否则 $R^2M^2\le B$，$\sqrt R\asymp B^2 L$，由 (3)、(5) 有 $B^2\le C A(A+B)$，即 $A\ge c B$。由于 $B\to\infty$，扣掉一便给 (1)。

临界性有两处作用。参照温度的构造用磁化率发散，插值和选择半径则使用临界全格的红外上界和磁化消失。所有几何常数与 $h,R$、首达层、有限大盒及电荷无关。没有把辅助的 $\beta_*$ 用于定义实际的横向质量。

当前界仍达不到三次压强所需的 $m\gtrsim(hM)^{1/3}$。按 $\chi m$ 计，所需增益是 $\chi(hM)^{1/3}=\chi^{2/3}M^{2/3}\ge c M^{-2/3}$，超过 (1) 所保证的量。损失之一是 (9) 只用到了到达各层的加权总次数，在同一条终点轨迹上尚未利用先前削弱与以后返回之间的关系。
