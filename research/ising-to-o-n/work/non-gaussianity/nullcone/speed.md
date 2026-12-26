# 只用真实条件概率的旋转速度判据

**研究推导，待复核。** 取[有限盒的整色割](local.md#定量的有限区域条件)，$l$ 为割面边长，$\sigma$ 是盒外紧邻自旋，$p=p^\sigma$ 为给定 $\sigma$ 后所有割面高斯记录的 Lebesgue 密度。维数 $n=N l^2$，$J$ 在每点的一张固定内部平面生成转动。这里不展开任何隐轴。每次取均值的零场真空为三维最近邻单位球面在 $m_*=0$ 时的平移不变态，$N\ge3$ 固定。两侧强度仍取 $a=\sqrt\beta e^{-t}, b=\sqrt\beta e^t$。

## 结论

定义条件记录整体转动的速度平方
$$
       T(p)=\sup_F
             \frac{\big|\int Jy\cdot\nabla F\,p\,dy\big|^2}
                       {\int|\nabla F|^2p\,dy} ,
           \qquad U_l=\sup_{-1<t<0} l^{-2}\mathbb E_\sigma T(p^\sigma).
$$
上确界取光滑紧支实测试，略去分母为零的项。若需可测性可取可数稠密族。固定充分小的 $c>0$，在 $\mu\downarrow0$ 时取 $l=\lfloor c\sqrt{\log(2/\mu)}\rfloor$，则有固定 $\epsilon>0$ 使
$$
                \boxed{\qquad
                     g(\mu)/\mu^2\lesssim U_l+\mu^\epsilon .
                      \qquad}                                       \tag{1}
$$
此处 $g$ 是体化学势增压。原[反对称分部](local.md#与条件角速度的关系)给 $T(p)$ 是任意试验余项平方的下界。本页说明在只付 $e^{C l^2}$ 的逐表常数及指数小误差后，这个量本身也足够。

令 $C_P(p)$ 表该记录律相对于普通梯度的 Poincaré 常数，还有
$$
        T(p)\le C\min\{l^2,\ l\log(2l)\,C_P(p)\}.
                                                                    \tag{2}
$$
特别若存在 $\delta>0$ 使以概率至少 $1-C l^{-\delta}$ 有 $C_P(p)\le C l^{1-\delta}$，例外概率对 $-1<t<0$ 一致，则 $g(\mu)\lesssim \mu^2(\log(2/\mu))^{-\delta/2}\log\log(4/\mu)$。也只须对下面的单个角度得分有相应的负一阶范数估计。尚未证明这些条件。

### 角度得分

写 $v(y)=Jy$ 及 $F_0=-p^{-1}\operatorname{div}(pv)$。有
$$
                        \int F_0^2 p\le C l\log(2l).                 \tag{3}
$$
确实取转角表 $\phi$ 在割的两层为一，盒外为零。给定 $\sigma$，在两层的真自旋上作转动时连同记录也作相同转动，噪声律不变。在整个盒内各点转速为 $\phi$，外点不动。于是 $F_0$ 等于这项变换对自旋密度的得分给定记录后的条件期望。自旋得分平方期望等于负对数密度的转角二阶导数期望，由旋转不变的先验作两次分部即可。每边贡献至多 $\beta|\nabla_e\phi|^2$。

具体取 $d(x)$ 为水平点 $x$ 到方形外的最近步数，深度 $j$ 为到所选两层的距离，令 $\phi=(1-j/d(x))_+$。每柱纵差及横差的平方和至多 $C/d(x)$，包含外边。因为相邻水平点的 $d$ 最多相差一，且离开 $j\le d+1$ 后各差均为零。总和至多 $C l\log(2l)$，由条件 Jensen 得 (3)。由于 $F_0$ 均值为零，用 Poincaré 给 (2) 的第二项，第一项由 $\int |v|^2 p\le C n$ 直接得到。

## 从梯度投影恢复有界的矩阵

以下给出所需的有限维事实。设 $p$ 为标准 $n$ 维正态与一个支在半径 $C_0\sqrt n$ 的概率的卷积，$J$ 反对称、算子范数至多一，仍取 $v=Jy$。存在光滑实反对称矩阵场 $H$，$\delta_p H=-p^{-1}\operatorname{div}(pH)$ 按行计算，满足
$$
 \begin{aligned}
       &\|H(y)\|_{\rm op} + \frac{|v(y)-\delta_p H(y)|}{1+|y|}
                                      \le e^{C n},\\
       &\int |v-\delta_p H|^2 p\le 2T(p)+e^{-n}.
 \end{aligned}                                                       \tag{4}
$$
常数只依赖 $C_0$。在本页记录上，$C_0$ 可对外界自旋和所列 $t$ 统一。给定 $\sigma$ 的混合权和真实记录密度光滑且可测，下文的选择也可测。

### 梯度部分

在 $L^2(p;\mathbb R^n)$ 中把 $v$ 正交投影到光滑紧支测试梯度的闭包，记为 $w$。故 $\int|w|^2p=T(p)\le Cn$，$b=v-w$ 满足 $\operatorname{div}(pb)=0$。令 $V=-\log p$。有
$$
    \nabla V=y-m,\qquad |m|\le C_0\sqrt n,\qquad
        \nabla m=\operatorname{Cov}(\text{位移}\mid y),\quad
                         0\preceq\nabla m\preceq C_0^2 n I .
$$
后两项由正态混合直接微分。因 $w$ 在分布意义下无旋，求 $-\operatorname{div} w+\nabla V\cdot w=F_0$ 的梯度并写 $u=\sqrt p\,w$，得到
$$
             -\Delta u+B(y)u=\sqrt p\,\nabla F_0,\qquad
             B=(|\nabla V|^2/4-\Delta V/2)I+\nabla^2 V .
$$
这个分布解光滑。具体地，右边连同 $-Bu$ 先属局部平方可积，内点 Laplace 正则性给局部二阶 Sobolev，重复得到任意阶。对固定小的 $d>0$，有
$$
               B(y)\succeq (|y|^2/8-C n)I,\qquad
                  |\sqrt p\,\nabla F_0|\le e^{C n-d|y|^2}.
$$
第二个估计用 $F_0=-m\cdot Jy$ 及上述条件协方差。这里及以下 $C$ 可放大。

因而有逐点界
$$
                           |u(y)|\le e^{C n-d'|y|^2}                 \tag{5}
$$
对某个 $d'>0$。说明常数的维数依赖。对 $\sqrt{|u|^2+\varepsilon^2}$ 求 Laplace 后令 $\varepsilon\to0$，得
$$
           (-\Delta+|y|^2/8-C n)|u|
                                \le e^{C n-d|y|^2}.
$$
先去掉正的平方势，对标准热核积分从时间零到一，
$$
      |u|\le e^{C n}e^\Delta|u|+
                    \int_0^1 e^{C n s}e^{s\Delta}e^{C n-d|y|^2}\,ds
                    \le e^{C' n}.
$$
第一项用 $\|u\|_2\le C\sqrt n$，分布式可用正热核及远处截断，导数移到热核后以平方可积性送截断。再取 $d'<d$ 充分小，$e^{C''n-d'|y|^2}$ 在 $|y|\ge R_0\sqrt n$ 是上式保留平方势时的上解，因为 $1/8-4(d')^2>0$。取固定大的 $R_0,C''$ 让内边界也成立。可先给上解加 $\varepsilon(1+|y|^2)$，在此区间仍是上解并控制无穷远，再在比较后送 $\varepsilon\to0$。由最大值原理即得 (5)。

### 无散度部分

令 $\gamma$ 为标准高斯密度，$a=p b/\gamma$，则 $\operatorname{div}(\gamma a)=0$。由 (5) 及
$e^{-C n-C\sqrt n|y|}\le p/\gamma\le e^{C\sqrt n|y|}$，可取固定 $0<\alpha<1/4$ 使
$$
                          |a(y)|\le e^{C n+\alpha|y|^2}.
$$
用相关系数 $e^{-s}$ 的 Mehler 算子 $Q_s$，取
$$
   h=\int_0^\infty e^{-s}Q_s a\,ds,\qquad
                    U_{ij}=\partial_j h_i-\partial_i h_j .
$$
则 $(1-\Delta+y\cdot\nabla)h=a$，$\operatorname{div}(\gamma h)=0$。后式因 $Q_s$ 自伴及 $\nabla Q_s=e^{-s}Q_s\nabla$，可先测试光滑紧支函数。由
$[\partial_i,-\partial_j+y_j]=\delta_{ij}$ 得
$$
                           \delta_\gamma U=a.
$$
$h$ 在平方可积空间由上述积分给出，局部光滑仍用椭圆方程。由 Mehler 核的一次导数，
$$
       \|\nabla Q_s a(y)\|_{\rm HS}
          \le \frac{e^{-s}\sqrt n}{\sqrt{1-e^{-2s}}}
                           [Q_s |a|^2(y)]^{1/2}
          \le \frac{e^{-s}\sqrt n}{\sqrt{1-e^{-2s}}}
                              e^{C n+\alpha |y|^2}.
$$
第二步按高斯平方完成积分，用 $e^{-2s}\le1-4\alpha(1-e^{-2s})$。故 $\|U(y)\|_{\rm HS}\le e^{C n+\alpha |y|^2}$。

取光滑径向 $\chi$，在 $|y|\le R\sqrt n$ 为一，在 $|y|\ge2R\sqrt n$ 为零，梯度至多二。令
$$
             H=\chi\,\frac{\gamma}{p}U,\qquad
           v-\delta_p H=w+(1-\chi)b+\frac{\gamma}{p} U\nabla\chi .
$$
由 (5)，$|b|^2p\le e^{C n-c|y|^2}$，同样 $\|U\|_{\rm HS}^2\gamma^2/p\le e^{C n-c|y|^2}$，后者用 $2\alpha<1/2$。故取固定充分大的 $R$ 可使后两项合计的平方积分至多 $e^{-n}/2$。在 $2R\sqrt n$ 内的全部点值取固定指数上界，外面 $H=0$，得到 (4)。

上述投影可从可数个测试梯度逐步正交化取得，因此有可测的平方可积代表。局部连续版本可用小球平均的极限取得，其余积分与微分均可按可测运算完成。将 (4) 应用于每份边界自旋后，在[局部估计 (1)](local.md#定量的有限区域条件)取 $B_l=e^{C N l^2}$、$\Delta_l\le 2U_l+l^{-2}e^{-N l^2}$，把 $c$ 取得足够小，全部附加项均为 $\mu$ 的正幂。这证明 (1)。
