# 正大质量处的条件标量协方差

**研究推导，待复核。** 使用[大正质量的粗标量作用](../convex/action.md)和[真实活动积分替换](../current/heavy.md)。取 $a=a_h=d5^{-h}$，$s=5^{N-h}$，$g=e\sqrt a$，$\ell=-\log g$。固定充分大 $B$，
$$
                 t=\frac{2Be^2}a,\qquad \mu=\sqrt t\,a=\sqrt{2B}\,g .
$$
允许叠加随去格距趋零的物理质量误差。这里 $\mu$ 表格步单位的质量。所有估计在每个 $N>h$ 先取充分大共同体积，再送 $N$，最后送 $h$。常数 $C$ 独立于 $B$，$o_B$ 在任意充分大的固定紧段上一致。定好该段再选高处的锐窗常数 $K'$，真实中心不变。

## 结论

在固定边长的物理立方 $\Lambda$ 内积分实虚两分量的粗标量，外侧留固定物理余量 $\Omega$，共同小表在 $\Omega$ 外延零。盒边可适当取整以容纳边长 $\lceil\ell^4\rceil$ 格步的整块。用[条件密度替换 (5)](../current/heavy.md#条件密度的局部替换)的外部正测度 $d\mathsf m(y)$，限在外部好事件，$y$ 包括全体高度 $h$ 的键、盒外标量及保留变量。设 $\pi_y$ 为该页加入[软惩罚](../convex/action.md#块平均与软惩罚)后的标量条件律，积分域为逐站圆盘积 $|Z|\le\ell^3$。令
$$
  V=|\Lambda|,\qquad
  H=(A_s)_{\Lambda\Lambda}+\mu^2 I,\quad G=H^{-1},\qquad
  C_y=\operatorname{Cov}_{\pi_y}(Z,Z).
$$
$A_s$ 为[软钉自由 Hessian](green.md#粗协方差和插值)，$H,G$ 均对两个实分量作相同的直和。$L_y$ 为经典标量 Hessian 在全零数据沿外部给定实键角 $A$ 的一次项，限制在内盒。角未除以 $g$。

存在只读盒内圆周键的规范使得，记矩阵 Schatten 范数为 $\|\cdot\|_{\mathfrak S_p}$，
$$
 \boxed{\begin{aligned}
    \frac1V\int\|C_y-G+G L_yG\|_{\mathfrak S_1}\,d\mathsf m(y)
                &\le C\frac{g^2}{\mu}+o_B(g),\\
    \frac1V\int\|G L_yG\|_{\mathfrak S_1}\,d\mathsf m(y)
                &\le C\frac g{\sqrt\mu}.
 \end{aligned}}                                                     \tag{1}
$$
$L_y$ 只在两个实分量之间有矩阵元。因此对两个分量取相同实核的二次读数时，第一行中的 $G L_y G$ 对迹的贡献恒零。距边界至少固定物理距离的内站上，$\mathbb E_{\pi_y} Z_x=O_{B,j}(g^j)$ 对每个固定 $j$ 一致成立。以真实正活动积分的条件律代替 $\pi_y$，(1) 及内站均值估计在外部平均后仍成立，误差次数在选择 $K'$ 前给定。

## 规范与矩界

在含 $\Omega$ 的稍大立方内，取面主角除以 $g$ 的表，用[盒内反射延拓](../guard/sparse.md#盒内的规范与较粗读数)在双倍环面取 $D^*\Delta_+^{-1}$ 后限回。主角闭合时，所得表乘 $g$ 给原键的一份实规范 $A$，在盒内按一棵树固定相位即可。主角不闭或此表不满足[实势与标量的点界、块界](../current/heavy.md#实势的平方平均)时计为失败。按[真实读数的守卫](../guard/half.md#结论)，面主角与真面一致以外的概率小于 $g$ 任意幂。真面延拓后的各行有统一的次高斯参数，块协方差上界的迹与范数至多 $Cm^3,Cm^2$，其中 $m=\lceil\ell^4\rceil$，由反射延拓的二阶算子范数至多 $\sqrt8$ 及所引实势估计得到。故放弃失败集只损失比任意幂小的概率。这一选择在给定 $y$ 时固定。

沿用[标量条件积分的比较](../current/heavy.md#标量条件积分的-hessian)，$\mathsf m$ 总质量为 $1-O_j(g^j)$，软惩罚律与正活动积分的真实条件律之间的总变差在 $d\mathsf m$ 平均后至多 $O_{B,J}(g^J)$，$J$ 可预取任意大。惩罚项未必在每个给定条件下都小。下文用尖括号表示 $d\mathsf m\,d\pi_y$ 的积分。由[真实标量的固定阶矩](../guard/half.md#结论)及上述角界，
$$
       \sup_x\langle |Z_x|^4+|A_x/g|^4\rangle\le C .                 \tag{2}
$$
这里 $|A_x|$ 取三根出键的欧氏范数。确实真实测度乘活动因子只会减小非负积分，所读规范势只在主角与真面不符时需要点界。$d\pi_y$ 下的点界是对数幂，故条件律替换保持 (2)。同理，任一块触发惩罚，或任一内站 $|Z|>\ell^3/2$ 的总概率至多 $O_{B,J}(g^J)$。$\Omega$ 的站数只有 $O(g^{-6})$，以下可将 $J$ 取得大于一切固定的体积、场值及逆质量的幂损。

将外部标量乘 $\theta\in[0,1]$。强凸性与[带权协方差 (8)](../current/shield.md#带指数权的协方差)在整段成立。$\theta=0$ 时整体相位不变给均值零。对 $\theta$ 求导所得协方差的一槽为单站 $Z_x$，另一槽为 $\partial_\theta V^+$，后者对内站标量的梯度受 $C_B\ell^C\sum_{z\notin\Lambda}e^{-c d(z,\cdot)}$ 控制，由[逐站二阶导数](../convex/action.md#局部导数与纯角项)得出。取权 $\exp(c'\mu d(x,\cdot))$，将对偶范数粗估为 $C\mu^{-1}$ 倍二阶范数，得到固定内区的导数至多 $C_B g^{-C}e^{-c''\mu/a}$。积分即给均值结论。

## Hessian 的分解

记 $M$ 为惩罚后标量 Hessian。由[强凸性 (2)–(3)](../convex/action.md#尺度与结论)，有 $M\succeq cH$。写
$$
      M=H+L_y+T+U,\qquad
      -C_Bg^2 H\preceq T\preceq C_B g^2 H,\qquad
      \langle U^2\rangle\preceq Cg^4 I .                            \tag{3}
$$
其中 $T$ 确定。具体说明后两项。

* 全零数据的相互作用项为 $g^2 R$。$R$ 是平移不变实对称核，在两个分量相同，[常模系数及其传递 (5)](../convex/action.md#平坦数据的标量二次型)给行和 $2B+O(1)+o_B(1)$，$O(1)$ 独立于 $B$。这里使用 $D_{N-h}=1+O(a^2)$，及改窗后**中心**系数的统一上界。减去行和乘恒等后靠指数尾与位移差得到 $C_B\|\nabla u\|_2^2$ 的二次型上界，取绝对值也成立。乘 $g^2$ 后将此部分记入 $T$。$2B g^2 I$ 已归入 $H$。剩余行和、经典负质量的 $O(a^2)$ 改动及相互作用的非零数据改动 $O_B(g^3\ell^C)$ 归入 $U$，均有算子范数至多 $C g^2$。
* 经典部分减零点及一次角项后，每个 $(x,z)$ 实块的范数至多
  $$
       C g^2 e^{-c d(x,z)}
              \sum_v e^{-c d(x,v)} (|Z_v|^2+|A_v/g|^2).
  $$
  这是[小角展开](../convex/action.md#小角与非零标量)逐矩阵元使用四阶导数。由 (2)，该界的二阶范数至多 $C g^2 e^{-c d(x,z)}$，故对确定向量 $v$ 有 $\langle\|U_{\rm cl}v\|^2\rangle\le Cg^4\|v\|^2$。惩罚 Hessian 的范数为 $O(g^2\ell^6)$，且只在上述稀有事件上非零。合并即得 (3)。

## 迹估计

自由二次型的格梯度下界给
$$
      \operatorname{Tr}G\le CV,\qquad
      \operatorname{Tr}G^2\le CV/\mu,\qquad
      \|D G^{1/2}\|\le C .                                         \tag{4}
$$
前两式用 Dirichlet 立方的正弦特征值按径向求和。$D$ 取延零后的最近邻差。记 $R_1=L_y+T+U$，将证
$$
  \left\langle\|G^{1/2}R_1 G\|_{\mathfrak S_2}^2\right\rangle
                     \le C g^2 V/\mu+o_B(gV).                      \tag{5}
$$
$T$ 部分由 (3) 至多 $C_B g^4\operatorname{Tr}G$。$U$ 部分至多 $C\mu^{-2}g^4\operatorname{Tr}G^2$，也满足要求。

由[共轭反号及局部导数](../convex/action.md#小角与非零标量)，$L_y$ 的一角系数在复标量指标为纯虚 Hermitian，绝对值至多 $C e^{-c(d(x,z)+d(x,b))}$，其中 $x,z$ 为标量站、$b$ 为键。将 $\operatorname{Im}(\bar u_x u_z)$ 写作 $\operatorname{Im}(\bar u_x(u_z-u_x))$，沿坐标路拆差，极化回实对称型。于是 $L_y/g$ 为
$$
                  J^* D + D^*J
$$
型的求和。更明确地，固定 $z-x,b^--x$、键方向及路径中的一段后，$J$ 把实分量平移、乘有界确定系数及一枚按固定偏移读取的 $A_b/g$，再送至该段所在的键。各平移含延零或限制，保留的两端需在内盒。系数上界随所取指标绝对可和，路径长度由指数尾支付。对已提出上界的每份 $J$，
$$
 \left\langle\|J G^{1/2}\|_{\mathfrak S_4}^4\right\rangle
        \le C\sum_{x,z}\|G(x,z)\|^2
                 \left\langle|A_{x+i}/g|^2 |A_{z+i}/g|^2\right\rangle
        \le C\operatorname{Tr}G^2 .
$$
$i$ 表相应偏移，第一步用 $J G J^*$ 的平方迹。于是
$$
 \begin{aligned}
  \|G^{1/2}D^*J G\|_{\mathfrak S_2}
       &\le C\|J G^{1/2}\|_{\mathfrak S_4}\|G^{1/2}\|_{\mathfrak S_4},\\
  \|G^{1/2}J^*D G\|_{\mathfrak S_2}
       &\le \|J G^{1/2}\|_{\mathfrak S_4}\|D G\|_{\mathfrak S_4}
        \le C\|J G^{1/2}\|_{\mathfrak S_4}\|G^{1/2}\|_{\mathfrak S_4}.
 \end{aligned}
$$
平方后积分并按 $L^2$ 三角不等式求和，得 $L_y$ 部分至多 $C g^2\operatorname{Tr}G^2$，证明 (5)。左乘 $G^{1/2}$ 改取迹范数，按 (4) 再付 $C\sqrt V$，即得 (1) 第二行。

## 上下两个协方差界

圆盘积上 Brascamp–Lieb 给 $C_y\preceq \mathbb E_{\pi_y}M^{-1}$。在[带权协方差的证明](../current/shield.md#带指数权的协方差)取权一，将梯度配对改用 $M,M^{-1}$ 即得。预解式为
$$
          M^{-1}=G-G R_1 G+G R_1 M^{-1} R_1 G .
$$
最后一项半正定，由 $M^{-1}\preceq CG$ 及 (5) 给出所需平均迹界。

下侧取圆盘内的光滑乘积切口 $\chi$，逐站因子在 $|Z|\le\ell^3/2$ 为一、$|Z|\ge 3\ell^3/4$ 为零，各阶导数有界。置 $R=\chi\,\partial_Z V^+$。分部积分给
$$
 \begin{aligned}
  \mathbb E_{\pi_y}[(Z-\mathbb E_{\pi_y}Z) R^{\mathsf T}]
       &= I+E_{1,y},\\
  \mathbb E_{\pi_y} RR^{\mathsf T}
       &=\mathbb E_{\pi_y} M+E_{2,y}.
 \end{aligned}
$$
第一式的误差来自 $\chi-1$ 与 $\partial_Z\chi$，第二式用 $\chi^2\partial_Z V^+$ 作试验向量，误差来自 $\chi^2-1$ 与 $\partial_Z\chi^2$。各项按逐站作用导数至多 $C_B g^{-C}$，只在上述稀有事件非零。故两个误差积分的迹范数代价即使另乘 $\|G\|^2$ 仍可小于 $g^3$。对 $Z-\mathbb E_{\pi_y}Z-GR$ 取二阶矩得
$$
   C_y\succeq G-G\mathbb E_{\pi_y}(R_1)G
                  +E_{1,y}G+G E_{1,y}^{\mathsf T}-G E_{2,y} G .
$$
此处允许 $R$ 的均值非零。两个半正定序界夹住同一矩阵加上述误差，按正负谱投影分别取迹即可控制差的迹范数。最后
$$
   \|G T G\|_{\mathfrak S_1}\le C_B g^2\operatorname{Tr}G,\qquad
   \langle\|G U G\|_{\mathfrak S_1}\rangle
      \le \|G\|_{\mathfrak S_2}
           \langle\|U G\|_{\mathfrak S_2}^2\rangle^{1/2}
      \le Cg^2\operatorname{Tr}G^2 .
$$
合并证明 (1)。全过程只对已替换的光滑作用作分部积分，真实锐窗保持原样。
