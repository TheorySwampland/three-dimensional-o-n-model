# 同一条件均值的高斯试测度

**研究推导，待复核。** 本页处理靠近平衡单极簇的内区，下一页以[外部极化及标记回路](range.md)合并。沿[全格动量上界](momentum.md#结论和参数)的原 GG 参数和有界物理质量平方平移工作。[早期试测度](determinant.md#用真空作带荷的试测度)直接去掉盒内势，下面改用真实条件均值和一份无质量高斯涨落，并以势梯度的条件协方差控制余项。

## 结论

令 $q$ 为固定个数的整数荷组成的零和表，格点直径至多 $R\ge1$，一个荷在原点。所有常数可依赖固定荷列表和参数紧集。$A=-2\pi\mathcal R^*G s$ 用[短坐标路径和](charged.md#量词和估计)，$s$ 支在半径 $R+2$ 内。取盒 $\Lambda$ 半径 $L\ge100(R+2)$，$gL\le c_0$ 充分小。把 $A$ 乘以在半径 $L/4$ 内为一、$L/3$ 外为零、最近邻差分至多 $C/L$ 的确定截断，称所得联络为 $A_0$，置 $A_1=A-A_0$。用[只扭标量跳跃的配分比](polarization.md#定义和结论) $W$。令 $G_b$ 表 $\Lambda$ 内 Dirichlet 磁 Laplace 的逆，$\mathcal D_\Lambda(v)=\log\det_{\mathbb C}G_0-\log\det_{\mathbb C}G_v$。则
$$
        -\log W(A_0)\le \mathcal D_\Lambda(A_0)
                     +C\left[(gL)^2+R/L\right].                   \tag{1}
$$
先在有限环面用 $G_n$ 定义 $A$，上式允许加热力学极限消失的量，下文省略这个量。这里的 $W$ 也可用定支撑 $A_0$ 的极限按原积分直接定义。

## 真空条件下的势能误差

固定规范变量、外部复标量，按真实未扭转真空取盒内标量条件律 $P$，均值为 $m$，写 $E_P$ 为内平均、$E$ 为含外部的真空平均。置
$$
    V(\phi)=\sum_{x\in\Lambda}
         \big(\lambda |\phi_x|^4+\tfrac12 m_{\rm b}^2|\phi_x|^2\big),
       \qquad \lambda=\kappa g^2,\quad |m_{\rm b}^2|\le Cg^2 .
$$
记 $Q_b$ 为均值 $m$、协方差 $G_b$ 的高斯律，协方差按两个实分量读取。则
$$
              E\left|E_P V-E_{Q_b}V\right|\le C g^4 L^4 .           \tag{2}
$$
关键在于两种内平均的均值相同，避免支付整盒真空能。

记 $K_b=G_b^{-1}$，作用在两个实分量上。Dirichlet 间隙至少 $c/L^2$，因为带角能量逐键控制模长的格梯度。取 $c_0$ 足够小，$P$ 的 Hessian 在实序上至少为 $K_b/2$。条件于外部，取 $X=\phi-m$、独立 $Y\sim N(0,G_b)$，令
$$
           \phi_t=m+\sqrt t X+\sqrt{1-t}Y\qquad(0<t<1).
$$
以下角括号只对这两份内变量平均。以 $X$ 的真实分部积分和 $Y$ 的高斯公式抵消二次项，
$$
  \frac{d}{dt}\langle V(\phi_t)\rangle
        =-\frac1{2\sqrt t}
          \left\langle(\nabla V(\phi)-\langle\nabla V(\phi)\rangle,
                                  G_b\nabla V(\phi_t))\right\rangle . \tag{3}
$$
确实，真空条件作用的一阶导数为 $K_b X+\nabla V(\phi)-\langle\nabla V(\phi)\rangle$，其常量部分由均值方程消去。两份律的分部积分均合法，端点可由矩连续性恢复。

在 (3) 右侧第二因子也可减去其内均值。由[凸势的 Brascamp–Lieb 界](../diagonal/pressure.md#带窗实积分的统一二次界)用于 $P$ 与高斯的乘积律，逐坐标相加得
$$
   \left\langle\|G_b^{1/2}(\nabla V(\phi_t)
                   -\langle\nabla V(\phi_t)\rangle)\|^2\right\rangle
       \le 2\left\langle\operatorname{Tr}
                     (G_b V''(\phi_t)G_b V''(\phi_t))\right\rangle .
$$
第一因子同理取 $t=1$。每站 $V''$ 的范数至多 $Cg^2(1+|\phi_{t,x}|^2)$，$E\langle |\phi_{t,x}|^4\rangle\le C$，因真实真空有[统一模长尾](../diagonal/density.md#零背景的常模和涨落)，$m$ 用 Jensen，高斯协方差对角有界。每块 $|G_b(x,y)|\le G_0(x,y)\le C/(1+|x-y|)$。故迹的真空平均至多 $Cg^4\sum_{x,y\in\Lambda}G_0(x,y)^2\le C'g^4 L^4$。Cauchy–Schwarz 后对 $dt/\sqrt t$ 积分证明 (2)。

## 均值在连接串附近置零

[内部条件方差下界](determinant.md#盒内的条件均值)给
$$
           \sup_{|x|_\infty\le L/2} E|m_x|^2\le C/L .               \tag{4}
$$
其中使用的子盒 $w$ 误差为 $C(1/L+g^2L)$，中心误差为 $O((1+N)g^2)$，故对本页更大的 $L\le c_0/g$ 仍成立。令 $\theta$ 在半径 $2(R+2)$ 内等于 $\pi/2$，在 $4(R+2)$ 外为零，差分至多 $C/R$，$\chi=\cos\theta$。取新试律 $Q'$ 为均值 $\chi m$、协方差 $G_{b+A_0}$ 的高斯。以 $K_b^{\rm en}(m)$ 记含跨界跳跃和实际边界值的动能，其中 $m$ 在外部等于原标量。则
$$
        E[K_{b+A_0}^{\rm en}(\chi m)-K_b^{\rm en}(m)]\le C R/L .    \tag{5}
$$
先看只截断均值的损失。把 $\chi m$ 和 $(\sin\theta)m$ 的动能相加，第二份外部为零。相对于 $m$，每键只多
$$
           (1-\cos(\theta_x-\theta_y))
                           \Re(\bar m_x e^{ib_{xy}}m_y).
$$
舍去第二份非负动能，用 (4) 得 $C R/L$。再加入 $A_0$，正弦由真空共轭对称抵消，所付至多 $C/L$ 乘
$\sum_{|x|_\infty\ge 2(R+2)-1}|A_0(x)|^2\le C'R$，由 Green 梯度逐点界。先切断均值避开了串附近的 $R\log R$ 损失。

## 磁高斯对角的变化

下证
$$
             E(E_{Q'} V-E_{Q_b} V)\le Cg^2L^2.                     \tag{6}
$$
固定协方差 $G_{b+A_0}$ 时，把均值 $m$ 改成 $\chi m$ 的四次势变化非正，二次势的增加至多 $Cg^2\sum_{\theta\ne0} E|m_x|^2\le C g^2 L^2$。而只改协方差的势变化绝对值至多
$$
        C g^2\sum_x E\left[(1+|m_x|^2)
                  |G_{b+A_0}(x,x)-G_b(x,x)|\right] .
$$
有 $|m_x|^2$ 的项在内半盒用 (4)。外半盒只有达到 $A_0$ 支撑再回到 $x$ 的游走贡献，按首次命中后普通 Green 核上界，单个对角差至多 $C/L$，用 $E|m_x|^2\le C$ 即可。

另一项用 $0\le G_b(x,x),G_{b+A_0}(x,x)\le G_0(x,x)$，以及 $1-\cos(a+b)\le2(1-\cos a)+2(1-\cos b)$，只需分别估计 $b$ 和 $A_0$ 相对零场的对角损失。对 $b$，$E(G_0(x,x)-G_b(x,x))\le C g^2 L$。在盒内如[普通 Green 列试函数](polarization.md#截断和对角差)，取局部实势规范并试用同盒 $G_0$ 第 $x$ 列，平方和至多 $CL$，得此式。对 $A_0$，游走展开给
$$
           \sum_x(G_0(x,x)-G_{A_0}(x,x))\le C L^2 .
$$
长度 $l>L^2$ 由 $C L^3\sum_{l>L^2}l^{-3/2}$。较短的回路以 $A_0=A-A_1$ 分开，$A$ 每长度的根点损失至多常数，由[游走界 (7)](string.md#每一回路长度的相位损失)。$A_1$ 按[面积估计](../gauge/coulomb.md#闭游走的充分条件)至多 $C\sqrt l\,\|d A_1\|^2$。在全格上
$$
        \|A_1\|^2\le C R^2/L,\qquad \|d A_1\|^2\le C R^2/L^3,       \tag{7}
$$
由 $|A(x)|\le C R/|x|^2$、$|d A(x)|\le C R/|x|^3$ 及截断差分，后式也可直接对 $G$ 作二阶差分。故短回路总损失至多 $C(L^2+R^2)$。以上确定相位均可在固定盒先送热力学极限，因 Dirichlet 余项有普通回返概率控制。得到 (6)。

## 试测度比较

令 $Z_{\rm int}(b)$ 为条件配分，采用与 (5) 相同边界。给定均值 $m$ 和二次动能 Hessian $K_b$，熵减动能的最大值在 $Q_b$ 达到，这是非负相对熵。故
$$
       \log Z_{\rm int}(b)
          \le C_\Lambda+\log\det_{\mathbb C}G_b
                     -K_b^{\rm en}(m)-E_P V .
$$
而以 $Q'$ 直接试验有
$$
       \log Z_{\rm int}(b+A_0)
          \ge C_\Lambda+\log\det_{\mathbb C}G_{b+A_0}
                     -K_{b+A_0}^{\rm en}(\chi m)-E_{Q'} V .
$$
从真空边缘取两份配分比的平均是 $W(A_0)$，因 $A_0$ 没有外键。Jensen 后代入 (2)、(5)、(6)。行列式差取平均时每回路的 $1-\cos\oint A_0$ 只再乘 $E\cos\oint b\le1$，由共轭对称。故得 (1)。
