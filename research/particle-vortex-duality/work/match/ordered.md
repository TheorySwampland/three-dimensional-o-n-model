# 有序侧的整数荷与长波磁通

**研究推导，待复核。** 固定有序温度的三维余弦 XY，以及固定格距、在[物理质量有序半轴](../current/ordered.md)的原齐次 GG 模型。这里得到一项限于长波的联合对应。外荷取任意固定整数，位置可以穿过磁通窗。归一化后的荷只有一枚共同的圆周相位，长波磁通有一份独立的横向高斯律。证明对磁通的所有矩使用带接触的扭转导数。

## 两份固定格距的律

以下长度先按各自格步计。分别取下列输入。

* **XY** 取无限格零场自由态，$\beta$ 固定，令齐向磁化 $m_\beta>0$。由[刚度阈值](../../../ising-to-o-n/work/continuity/onset.md#定理)有 $\rho_\beta>0$，使用该处的 $\beta_m$，不需要 $\beta_m=\beta_\chi$。$\mathcal I$ 为正向 Fourier 净流，$Z_x=e^{i\theta_x}$ 为角自旋，$[q;\cdot]$ 为[有限荷正测度](../lattice/cosine.md#局部可观测量的双向变换)。设 $\sigma=\rho_\beta$。
* **GG** 取一个充分细的固定层 $N$，物理质量平方平移 $t\ge t_0$，取[任一单侧真空](../current/layer.md#结论)。$\mathcal I=*F_{\rm unit}/(2\pi)$ 用单位电荷实面，等于 $g_N/(2\pi)$ 乘动能单位读数。$g_N=e\sqrt\epsilon$，$c_N=g_N^2/(4\pi^2)$。$Z_x=e^{i\theta_x}$ 表[对偶角表示](../lattice/maxwell.md#定理一有涡线代价的-villain-权)的点荷，$[q;\cdot]$ 是只把 $dm=0$ 换成 $dm=q$ 的正测度，除无荷配分。设 $\sigma=c_N U_{N,t\pm}>0$，其中 $U_{N,t\pm}$ 是[零动量留数](../current/zone.md#结论)。固定表时可用[有限路径移位](../current/ordered.md#从两份目标积分到任意偶边长)定义其热力学读数。

两处对总荷非零的表均按零计，$[q;1]=\mathbb E Z^q$。记 $a_0=1$、$a_{-b}=a_b$，对 $b\in\mathbb N$ 取
$$
                   a_b^2=\lim_{|x|\to\infty}
                                  \mathbb E Z_0^b\overline Z_x^b .
$$
以下证明 $a_b>0$。这些系数分别由各自的定层真空给定。在 GG 中不要求对 $N$ 有统一正下界。

## 联合读数

给定 $\lambda\to\infty$，两侧分别取
$$
       L=\lambda/\sigma,\qquad
       I_\lambda(h)=\frac1{\sqrt\lambda\,L}
               \sum_{l} h_{i(l)}(l_{\rm mid}/L)\,\mathcal I_l ,
                 \qquad h\in C_c^\infty(\mathbb R^3;\mathbb R^3).
$$
第一因子即 $1/(\sqrt\sigma L^{3/2})$，使用单位荷源 $L^{-1}$ 后再除以 $\sqrt\lambda$。每键中点值可改为沿该键的平均值。给定 $k$ 个整数 $b_j$，格点 $x_j(\lambda)$ 的两两格步间距趋于无穷即可，例如取同一组互异宏观点在两侧各自的最近格点。令 $q_\lambda=\sum_j b_j\delta_{x_j(\lambda)}$。有
$$
  \boxed{\qquad
   \frac{[q_\lambda;\exp(i I_\lambda(h))]}{\prod_j a_{b_j}}
               \longrightarrow
       \mathbf1_{\{\sum_j b_j=0\}}
                               \exp(-\|P_T h\|_2^2/2).
           \qquad}                                                 \tag{1}
$$
收敛含所有固定阶联合导数，允许重叠。右端也可写成独立的 Haar 相位 $U$ 和白噪声 $W$ 的读数 $\mathbb E[\prod_j U^{b_j}e^{iW(P_T h)}]$。这是两个带源泛函的同一极限。左侧以带荷正测度读取，未假定真空净流、真实磁通及对偶角同时有一份联合正概率。

## 真空与角权

以下以 $v$ 表 $I_\lambda(h)$ 中的键系数表。则 $\|v\|_2$ 有界，$\|v\|_\infty\to0$，对每个固定平移 $a$ 有 $\|\tau_a v-v\|_2\to0$。两侧均有
$$
               [q;\exp(i(v,\mathcal I))]=\mathbb E Z^q D(v)
                                                                    \tag{2}
$$
于各自的角表示。对所用序列，
$$
      \sup_\lambda\|D(v)\|_2<\infty,\qquad
                 \|D(\tau_a v)-D(v)\|_2\longrightarrow0 .          \tag{3}
$$
GG 侧 $D(v)=\exp[-(v,Y)-c_N\|v\|^2/2]$，其中 $Y=c_N(D\theta-2\pi k)$ 是对偶角表示的实边表。由 (2) 的真空特征函数至多一，$\mathbb E e^{(v,Y)}\le e^{c_N\|v\|^2/2}$。这给 (3)，可对实指数差应用 $|e^x-e^y|\le|x-y|(e^x+e^y)$ 和 Hölder。真空特征函数的极限由[固定格距高斯律 (3)](../current/zone.md#结论)得到。

XY 侧由[角扭转](../lattice/cosine.md#先固定磁通的边界)，写 $u_l=\theta_y-\theta_x$，$j_l=\beta\sin u_l$，有
$$
      \log D(v)=\beta\sum_l[\cos(u_l+v_l)-\cos u_l]
             =-(v,j)-\tfrac12\beta\sum_l v_l^2\cos u_l
                         +O(\beta\|v\|_\infty\|v\|_2^2).
$$
原对数至少为 $-(v,j)-\beta\|v\|^2/2$。真空特征函数至多一给 $j$ 的次高斯界，加上二次项差的确定界 $\beta\|v\|_2\|\tau_a v-v\|_2$ 即得 (3)。

在零场自由态，取向不变的局部读数与[零角正边界态](../../../ising-to-o-n/work/continuity/order.md#结论)相同。令 $b=\beta\mathbb E\cos u_l$。由该态混合性，$\beta\sum v_l^2\cos u_l$ 在均方中趋于 $b\|h\|_2^2/\rho_\beta$。在[角流的联合低频公式 (2)–(3)](../../../ising-to-o-n/work/continuity/crossover.md#联合低频公式)中取 $N=2$、零场，$(v,j)$ 趋于中心高斯，方差为
$$
           \frac b{\rho_\beta}\|h\|_2^2-\|P_T h\|_2^2 .
$$
纵向系数来自横向自旋的梯度，取向不变的 $j$ 也可全在自由态读取。由指数矩界，$\mathbb E D(v)\to\exp(-\|P_T h\|_2^2/2)$。这里保留了余弦的二次接触项，若删去它会剩下另一个白噪声项。

## 分离角角色

在每份角律的普通 $L^2$ 中，平移不变投影记 $P_0$。所用有序态有一枚平移不变、整体旋转时乘 $e^{i\alpha}$ 的单位圆变量 $U$。中性子代数平移混合。对各整数 $b$，
$$
                      P_0 Z_x^b=a_b U^b,\qquad a_b>0 .
$$
XY 用[旋转混合分类](../../../ising-to-o-n/work/continuity/state.md)及正边界混合。正边界单点 $b$ 阶矩严格正，因为可由 $b$ 枚相距充分远的单位角的正期望经[有限箭头搬运](../../../ising-to-o-n/work/continuity/order.md#正边界的极端性与四单位电荷)得到，固定任意正整数 $b$ 的路径数均有限。GG 用[带荷不变空间](../lattice/ergodic.md#带荷不变空间)及[定层有序性](../current/ordered.md#结论)，单侧律所需的混合已由[实面与紧角反演](../current/fiber.md#共同局部极限与混合)及有限路径移位传给中性角。取 $U$ 为 $P_0 Z_0$ 除以其模。$P_0Z_x^b$ 的系数同样为正，因为与 $b$ 枚同荷单位角的平均作配对非负，且不能为零。后一项也可由[多荷下界](../current/ordered.md#多荷与任意端距)直接得到。

下面用一个多点事实。令 $H_j$ 是任意固定的有界角词，各支在固定有限区域内。若两两距离趋于无穷，则
$$
       \lim\mathbb E\prod_j\tau_{x_j}H_j
                        =\mathbb E\prod_j P_0H_j .                  \tag{4}
$$
确实，令 $A_l$ 是边长 $l$ 立方上的平移平均。固定 $l$，将各 $H_j$ 独立换成 $A_lH_j$，左边只差趋零量。这用[互离配置的解析图 (1)](../../../ising-to-o-n/work/ward/flux/chart.md#结论)中有界局部读数的版本，有限平移改动至多 $C_{l,H}/D$，$D$ 是最小距离。说明 GG 角律的适用性。该版本沿整组移动只用坐标及面对角平面的正转移和两端反射范数的上确界控制。这里有[坐标切面](../lattice/positive.md#格点反射正性)及[面对角切面](../lattice/stiffness.md#角表示和谱锥的接入)，经过镜面的变量可先放在留有固定余量的两端。随后只用整格插值及切分方向几何，故无需磁 Wick 配对。最后 $\|A_lH_j-P_0H_j\|_2\to0$，其它因子有界，依次替换后令 $l\to\infty$ 即得 (4)。这一步适用于每个固定的 $l$，不要求对增长支撑的任意多点有混合速率。

## 让各角插入脱离同一份流源

只需 $\sum b_j=0$。置 $H_\lambda=\prod_j Z_{x_j}^{b_j}$，$a_*=\prod_j a_{b_j}$。由 (4) 有 $\mathbb E H_\lambda\to a_*$。此时不能将每枚角的位置独立移动而固定流源。改对整个 $H_\lambda$ 作同一个平移。由 (3)，对每个固定的 $l$ 都有
$$
        \mathbb E H_\lambda D(v)
                           =\mathbb E (A_lH_\lambda)D(v)+o_l(1),
$$
其中误差在 $\lambda\to\infty$ 时消失。对任意两份固定平移 $a,a'$，用 (4) 于各局部中性对，得
$$
       \lim_{\lambda\to\infty}
          \mathbb E (\tau_a H_\lambda)\overline{(\tau_{a'}H_\lambda)}
                  =\prod_j\mathbb E Z_a^{b_j}\overline Z_{a'}^{b_j}.
$$
再对两份平移平均，$l\to\infty$ 时右端趋于 $a_*^2$，因为每个因子的远距极限为 $a_{b_j}^2$。所以
$$
          \lim_{l\to\infty}\lim_{\lambda\to\infty}
                    \|A_lH_\lambda-a_*\|_2=0 .
$$
由 (3) 和两边真空极限得 (1)。

最后对有限组复系数的线性组合，取 $v$ 为相应复表。GG 的 (2) 用角表示取模后，以上界 $\exp(c_N\|\Im v\|^2/2)$ 乘实源的真空特征函数。XY 侧余弦的实部为 $\cos(u+\Re v)\cosh(\Im v)$，故同样有上界 $\exp(\beta\sum_l(\cosh(\Im v_l)-1))$。两种上界均在复紧集上一致，端点角色模长一。正常族及逐变量唯一性给联合导数收敛。中点值改成沿边平均，在二阶范数中的改动趋零，实源可用同一指数差界，复源再用正常族。

## 极限次序

GG 的实际物理长度是 $\epsilon L=\lambda/(c_e^2 U_{N,t\pm})$。由[零动量估计 (5)](../current/floor.md#一层先取长波)，在充分大且固定的 $t$ 上可对所有充分细层取 $U_{N,t\pm}$ 的共同正下界。因此 (1) 的极限也能在逐层先取热力学、再选充分大的 $\lambda_N\to\infty$ 的一条对角列上得到，对任一事先给定的可数测试族和互异宏观点表同时成立。取递增有限族的反设即可在每层选择同一长度。这里没有要求 $\lambda_N$ 仅按格距的某个幂增长。若只读真空磁通，亦可先取连续侧的[确定 Maxwell 律](../current/boost.md)，用 $c_e^2 w_{t\pm}$ 定物理长度。带荷结论未作这一次序交换，特别未证明在有限物理间隔的单极重构。
