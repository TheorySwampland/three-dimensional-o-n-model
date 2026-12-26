# 固定格距下的远处留数和单荷实面

**研究推导，待复核。** 在[长程序的角律](../lattice/stiffness.md#结论与反射条件)及[单侧真空](../current/layer.md#两端与遍历性)上工作，固定格距。下面把[轴向 Goldstone 留数](../lattice/residue.md)化为任意空间方向的点态渐近，还识别[单荷真磁通律](outward.md)在远处的平均场。没有把远距误差估为对格距一致。

## 结论

对固定 $b\in\mathbb Z\setminus\{0\}$，以 $m_b>0$ 表 $z_b(x)=z(b\delta_0-b\delta_x)$ 的平台。置 $U_b=M_b/\sqrt{m_b}$，其中 $M_b$ 是 $Z^b$ 的体积平均极限，$|U_b|=1$。令
$$
  L_b(x)=\operatorname{Re}(Z_x^b\overline U_b)-\sqrt{m_b},\qquad
  T_b(x)=\operatorname{Im}(Z_x^b\overline U_b).
$$
$U$ 无下标时为[真实磁通低频的本性上界极限](../lattice/stiffness.md#格点动量的序和闭性)，未除 $c$。有有限非负数 $\mathcal G_L,\mathcal G_T$ 满足
$$
 \begin{aligned}
      E L_b(0)L_b(x)&=\frac{\mathcal G_L}{4\pi |x|}+o(|x|^{-1}),\\
      E T_b(0)T_b(x)&=\frac{\mathcal G_T}{4\pi |x|}+o(|x|^{-1}),\\
      z_b(x)-m_b&=\frac{\mathcal G_L+\mathcal G_T}{4\pi |x|}
                                                   +o(|x|^{-1}),\\
                              U\mathcal G_T&\ge b^2 m_b .
 \end{aligned}                                                       \tag{1}
$$
两常数就是各自二点的轴向 Fourier 留数。对任意有限个有正平台的 $b$，横向交叉相关同样有留数矩阵，满足
$$
            U(\mathcal G_{T_b,T_{b'}})_{bb'}\succeq
                     (b\sqrt{m_b})_b (b'\sqrt{m_{b'}})_{b'}^{\mathsf T}.
                                                                    \tag{2}
$$
此外，边中点记为 $v=x+e_i/2$，在[反荷送到无穷远的概率](outward.md#任意方向的极限)下，
$$
            \boxed{\quad
       E_{b,\infty} X_{x,i}=\frac{b\,v_i}{4\pi|v|^3}+o(|v|^{-2}) .
               \quad}                                               \tag{3}
$$
所有渐近用欧氏距离，方向可动。$X=*F/(2\pi)$，故此系数与小球面上整单位磁通的约定相容。

## 反射核的远距导数

先取 $A$ 为有限个 $L_b,T_b$ 的实线性组合，$C_A(x)=E A(0)A(x)$。沿任一轴作反射。$U_b$ 可以在同一侧的远盒内用有界角平均逼近，所以 $A$ 在反射配对中按实标量变换。轴向的时间零标号也可用镜面内的远平均得到，因为[去掉零模后的方差估计](../lattice/stiffness.md#长程角的剩余方差)给平面盒平均的剩余二阶矩 $O(1/R)$。中性混合及不变角投影使 $A$ 没有平移不变部分。按[正间隙预测](../../../ising-to-o-n/work/continuity/prediction.md#结论)的同一证明，
$$
                       |C_A(x)|\le C_A'/(1+|x|).
$$
更直接地，对 $L_b,T_b$ 分别看沿轴的反射二点，都非负且和为 $z_b(ne_i)-m_b$，后者已有该上界。交叉项及带横移的二点用反射 Cauchy–Schwarz 即够。

另取 Poisson 极向量 $Y=c(D\theta-2\pi k)$，$0\le E YY^{\mathsf T}\le c I$ 由[两种磁通的式 (3)](../lattice/maxwell.md#定理一有涡线代价的-villain-权)。$A$ 与各分量 $Y$ 联合满足轴和面对角反射正性。[双盖角表示](../lattice/stiffness.md#角表示和谱锥的接入)中直接在正侧角及整数键上放 $Y$ 的截断，切面分解不变。联合律在所需极限中的识别可由[角源公式 (2)](../lattice/maxwell.md#定理一有涡线代价的-villain-权)完成，保留任意角角色及实边源，右侧读 $Y$ 的 Laplace 变换，左侧由有限串和真磁通局部律确定。角、$Y$ 的联合谱锥由同一反射证明给出，先用局部有界读数，再按反射范数逼近。

在轴反射空间令一步转移为 $e^{-H}$，能量无穷对应其零空间。一枚 $Y_i$ 放在离轴镜面一至两格内的正侧，记反射向量为 $v_i$。对整数 $r\ge1$ 有
$$
                \|e^{-rH}v_i\|^2\le C c r^{-3}.                   \tag{4}
$$
确实能量在 $[0,r^{-1}]$ 时，两维横动量模至多 $C/r$。将该标号在正时间 $0,\ldots,r$ 及横向边长为 $c_0 r$ 的盒上等权平均。$c_0$ 小时，平均乘子在这段谱上模有统一正下界，因时间因子至少为 $e^{-1}$，横向相位均在固定小弧内。平均的反射范数平方至多其普通二阶矩，由 $c I$ 上界至多 $C c r^{-3}$。这就控制了低能投影的质量。逐次按 $2^j/r$ 分能量带，用推进的指数衰减求和得 (4)。

对 $A(0),Y_i$ 分别记 $\alpha_A=1/2,\ \alpha_Y=3/2$。对任意这样的两读数 $F,G$，混合核 $C_{FG}(x)$ 的 $k$ 阶任意单位步差分满足
$$
         |\nabla^k C_{FG}(x)|
              \le C_{F,G,k}(1+|x|)^{-\alpha_F-\alpha_G-k}.          \tag{5}
$$
用 $x$ 绝对值最大的轴作时间，两边各推进空带的固定比例，向量范数由 (4) 和 $C_A$ 上界控制。中间的 $k$ 次差分各付 $C E$，因为横动量由能量控制，时间差按前向取，必要时先退 $k$ 步。余下的空带吸收 $E^k$，给 (5)。边的半步偏移只改变固定的起始标号。

## 分离点极限的旋转

沿任意 $R\to\infty$，由 (5) 可同时抽出
$$
              R^{\alpha_F+\alpha_G}C_{FG}(\lfloor R x\rfloor)
                             \longrightarrow B_{FG}(x)
$$
在 $x\ne0$ 局部一致，且 $|B_{FG}(x)|\le C |x|^{-\alpha_F-\alpha_G}$。边方向用中点取整。极限联合 Gram 核具有所有坐标及面对角镜面的反射正性，只需标号在开侧，接触项无关。

对标量二点和标量与 $Y$ 的混合二点，该极限分别为全正交不变的标量和协变的极向量。给出[复旋转](../../../ising-to-o-n/work/infrared/stiffness.md#复旋转)中此处用到的增长指数。沿任一允许法向 $t$，其余坐标固定。由[法向 Gram 半群](../../../ising-to-o-n/work/infrared/stiffness.md#法向解析性)，混合项解析到 $\Re t>0$，绝对值至多
$C(\Re t)^{-\alpha_F-\alpha_G}$。具体在两端各放深度 $(\Re t)/4$ 的标号，范数用本身二点的对角界，中间取收缩半群。将平面半径 $r$ 按 $\log r$ 作任意高斯平滑。在所引竖条中用 $d=r\sin z$，$\Re\cot z\gtrsim e^{-2u}$，$u=|\Im z|$。写 $\alpha=\alpha_F+\alpha_G$，向量标号数为 $p$。复角上界为
$$
         C e^{(p+2\alpha)u}\int_0^\infty
                     d^{-\alpha}e^{-c(\log d-u)^2}\frac{dd}{d}
                    \le C'e^{(p+\alpha)u}.
$$
相邻竖条按实轴重合部分粘合。两种情况的 $p+\alpha$ 分别为一和三，均小于四。立方对称给实周期 $\pi/2$，移动 Fourier 轮廓只剩常数项。取平滑宽度趋零便得到所述旋转。无需对 $YY$ 的两个向量标号证明这一较小的增长指数。

## 识别标量留数

对 $C_A$ 的 Fourier 变换，用 $[-\pi,\pi]^3$ 上归一 Haar 约定。由 (5) 的光滑二进壳分解，半径 $s$ 的壳对 Fourier 第 $j$ 阶导数的贡献至多
$$
               C_{k,j}s^{2+j}(1+s|p|)^{-k}.
$$
沿 $p$ 最大分量作离散分部求和即可。故在 $p\ne0$ 有光滑代表 $F_A$，$|\nabla^jF_A|\le C_j|p|^{-2-j}$。每壳的 $L^1$ 质量至多 $C/s$，因此是全频域 $L^1$ 收敛，原点也没有遗失的质量。

轴反射时间谱与横动量分解给几乎处处
$$
             F_A(t,q)=\int_{[0,1]}
                  \frac{1-\lambda^2}{(1-\lambda)^2+
                                       4\lambda\sin^2(t/2)}\,d\sigma_q .
$$
横动量的边缘由 $F_A\in L^1$ 绝对连续。因为谱锥，几乎各处 $q\ne0$ 的支撑远离一。乘 $4\sin^2(t/2)$ 后在 $0<t\le\pi$ 不减。由离开原点的连续性，单调性延到 $q=0$。故
$$
                \mathcal G_A=\lim_{t\downarrow0}
                             4\sin^2(t/2)F_A(t,0)
$$
存在且有限。上面的导数界使 $R^{-2} F_A(p/R)$ 在离零紧集上有局部一致收敛子列，且在扩大基本区间有 $C|p|^{-2}$ 支配。对子列用任意光滑紧支动量测试即知极限是 $B_{AA}$ 的 Fourier 变换。事实上位置端用 $R^{-2}\sum_x C_A(x)\delta_{x/R}$，$|C_A(x)|\le C/(1+|x|)$ 保证小球质量至多 $C(\eta^2+R^{-2})$，无原点接触项。由旋转及轴上的已知值，极限在 $p\ne0$ 等于 $\mathcal G_A/|p|^2$，动量原点也没有额外项。故 $B_{AA}(x)=\mathcal G_A/(4\pi|x|)$，每条子列给同一值。这证明 (1) 的前三式。有限实组合用极化。

对 $A=\sum_b a_b T_b$，[混合谱矩阵与轴值](../lattice/residue.md#精确扣除法向项)的证明原样给
$$
             U\mathcal G_A\ge
                      \left(\sum_b a_b b\sqrt{m_b}\right)^2.
$$
只需将该处 Ward 式中的源强由 $m$ 改为上式括号，这是 $T_b$ 已除掉 $\sqrt{m_b}$ 且角色荷数为 $b$ 所致。由此得 (2)。

## 识别真面均值

按[反荷极限 (1)](outward.md#任意方向的极限)的一次微分，
$$
            E_{b,\infty}X_{x,i}
                     =-\frac1{\sqrt{m_b}} E[T_b(0)Y_{x,i}] .
$$
因而 $R^2$ 倍均值在各子列的分离点极限是旋转协变的极向量 $J(x)$。由 (5)，$|J(x)|\le C|x|^{-2}$，按空间格点 Riemann 和可过原点，半径 $\eta$ 内的绝对质量至多 $C(\eta+R^{-1})$。实际离散散度等于 $b\delta_0$，以测试 $\xi(x/R)$ 求和分部即得 $\operatorname{div}J=b\delta_0$。径向场在 $x\ne0$ 上无散度，必为常数乘 $x/|x|^3$，源强确定常数为 $b/(4\pi)$。这与子列无关，得 (3)。
