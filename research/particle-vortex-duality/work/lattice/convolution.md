# 正高斯面权与余弦 XY 的卷积

研究推导，待复核。这里保留 [GG 原格的链角、跳跃项、无界复标量半径和四次势](maxwell.md#有限环面和方向)，只改变一项面权。新权处处正、实解析，近零场时与 Maxwell 权有指数精度的一致性，整量子磁通处的代价大为不同。主结论是**先取热力学极限**后，所有固定阶的裸单极矩和四舍五入磁通矩都与余弦 XY 相符，误差为格点电荷平方倒数的指数小量。适用温度包含 $\beta_\chi$。对实际磁通的结论见[连续余项](separation.md)。

## 定义和结论

在三维偶边长环面取 [Maxwell 页 (1)](maxwell.md) 的 $d\nu,H,F,X,R,q,g,c$。$F=db+2\pi m$ 是单位电荷的面磁通，$X=*F/(2\pi)$，$dm=q$，$g>0$，$c=g^2/(4\pi^2)$。取固定 $0<\beta_0\le\beta\le\beta_\chi$，把每个面的 Maxwell 权 $\exp(-t^2/(2c))$ 换成
$$
    W_{\beta,c}(t)=\sum_{j\in\mathbb Z} I_j(\beta)e^{-(t-j)^2/(2c)},
        \qquad t=F_p/(2\pi).
                                                                    \tag{1}
$$
它在 $|t|\le 1/2-\eta$ 上等于 $I_0(\beta)e^{-t^2/(2c)}(1+O_\eta(e^{-\eta/c}))$，任意固定阶导数对这个相对误差只多付 $c$ 的固定负幂。相反，$W_{\beta,c}(1)/W_{\beta,c}(0)\to I_1(\beta)/I_0(\beta)$。这项改动不能按小场 Taylor 系数从 GG 主定理中删去。

展开 (1)，用 $I$ 表示逐面对整数 $j$ 作星号得到的对偶边表。写 $Y=X-I$；只有 $\partial(I+Y)=q$ 受约束。对两份源 $A,B$ 定义
$$
   \mathcal F_q(A,B)=[q;\exp(i\langle A,I\rangle+i\langle B,Y\rangle)]_W,
$$
方括号为带 $q$ 插入的积分除无源真空配分，实际总磁通对应 $A=B$。可直接从 $X$ 读出的整数表记 $\widehat I=\operatorname{round}(X)$，平局任取。记 $[q;\cdot]_{\rm XY}$ 为[余弦整数流](cosine.md#局部可观测量的双向变换)的同一归一，流变量写作 $n$。下文 $[q;\cdot]$ 都按各自真空归一，未除带荷矩。

**定理。** 对每个固定 $d,p$ 和 $\sum_x |q_x|\le d$，所有对偶边 $e_1,\ldots,e_p$，允许重复和任意重叠，均有
$$
\boxed{\quad
  \limsup_{L\to\infty}
   \left|[q;\prod_{i=1}^p J_{e_i}]_W-
            [q;\prod_{i=1}^p n_{e_i}]_{\rm XY}\right|
  \le C_{d,p} e^{-b_*/c},\qquad J=I\ \text{或}\ \widehat I .
  \quad}                                                            \tag{2}
$$
$L$ 是环面边长，两侧先在同一环面比较。常数在给定温区和所有充分小 $c$ 上一致，在 $L$ 极限之前允许选择边和荷的位置，$b_*>0$ 可取 $1/792$。右边不依赖半径势的参数，只要求每个有限图上的积分存在且跳跃权如上。取热力学聚点时，左侧 XY 的固定窗极限是全格自由态。

因此在格距 $a\downarrow0$、$c\log(1/a)\to0$ 时，任意固定阶、格点展开系数绝对和只按 $a^{-1}$ 的固定幂增长的磁窗与流窗都可逐项转移。特别允许 $g^2=e^2 a$、固定 $e$。原有磁窗若有紧盒二阶矩界且正归一，这个多项式条件从同点项和二点非负已得到。未预设全格距磁极限、共形或多流紧性。

## 精确分解

按 $r=\partial Y$ 分组，直接有未归一恒等式
$$
  Z_q^W(A,B)=\sum_{r} Z_{q-r}^{\rm int}(A) Z_r^{\rm GG}(B).
                                                                    \tag{3}
$$
这里 $Z_r^{\rm GG}$ 指[改闭面约束的积分](maxwell.md)，并未假设它有连续极限。分别对约束作 Fourier 展开即得
$$
  \mathcal F_q(A,B)=
  \frac{\int e^{i q\cdot\theta}\exp[\beta\sum_e\cos((D\theta)_e+A_e)]\,
                  K(D\theta+B)\,d\theta}
       {\int \exp[\beta\sum_e\cos(D\theta)_e] K(D\theta)\,d\theta},
\qquad K(u)=\sum_k w(k)e^{-c\|u-2\pi k\|^2/2}.                         \tag{4}
$$
$d\theta$ 是自旋格 Haar 概率，$k$ 取全部对偶整数一上链。$w(k)$ 为 [Maxwell 页 $W(k)$](maxwell.md#定理一有涡线代价的-villain-权)，正、有界、在 $k\mapsto k+Dz$ 下不变。式 (4) 的证明也可直接用 (1) 的 Fourier 变换 $\sqrt{2\pi c}\,e^{\beta\cos v-cv^2/2}$。特别地，$K(D\theta)$ 作为点角函数的 Fourier 系数均非负，因这些系数正比于 $Z_{\pm r}^{\rm GG}(0)$，用 (3) 即可辨认系数。$K(D\theta)$ 在全局转角下不变。

由 (4)，实相位 $A,B$ 的分子去掉 $e^{iq\cdot\theta}$ 后是正数，又由原格真空特征函数知不超过分母。故对复边表，
$$
      |\mathcal F_q(A,B)|\le
      \exp\left[\beta\sum_e(\cosh(\Im A_e)-1)
                      +\tfrac c2\|\Im B\|^2\right] .                \tag{5}
$$
这给固定有限槽的所有矩界，且
$$
       [q;\mathbf1_{|Y_e|\ge1/2}]_W\le 2e^{-1/(8c)} .               \tag{6}
$$
事实上取 $B$ 纯虚，对两个单侧事件分别用指数矩。整数舍入出错必须发生 (6) 的事件，且 $|\widehat I_e|\le|I_e|+|Y_e|+1$。用并集和 Cauchy–Schwarz，(2) 中以 $\widehat I$ 代 $I$ 的费用至多 $C_p e^{-1/(16c)}$。

## 一个周期高斯给出任意角的小场混合

分母的归一角律记 $\mu$。先不乘 $\exp(\beta\sum\cos D\theta)$，把 $K(D\theta)$ 的和按 $[k]\in\mathbb Z^{\rm edge}/D\mathbb Z^{\rm site}$ 分组。设 $G=(D^\mathsf T D)^+$，$P=1-DG D^\mathsf T$。如[固定根点的高斯积分](maxwell.md#定理二分出-coulomb-自能)，每组质量正比于
$$
       w(k) e^{-c\|2\pi Pk\|^2/2}.
$$
组内角律是在实均值零空间取中心 $2\pi G D^\mathsf T k$、协方差 $G/c$ 的高斯，补上一个公共均匀转角，再逐点模 $2\pi$。这可由 Fourier 角色矩直接核对，换 $k$ 的代表只差整数转角和公共转角。

给协方差再加常数空间投影乘 $1/(12c)$ 不改模圆后的律，因为已有公共均匀转角。由 $D^\mathsf T D\le12I$，可分出**逐点独立**的方差 $1/(12c)$ 的高斯。模圆后其单点密度为
$$
       p(\theta)=\sum_{j\in\mathbb Z} u^{j^2} e^{ij\theta},
               \qquad u=e^{-1/(24c)} .
$$
它恰为固定大小 $h=16u$ 的不同方向的场的正混合。取卷积核 $e^{h\cos\theta}/I_0(h)$，另一密度的 Fourier 系数取
$$
           b_j=u^{j^2} I_0(h)/I_j(h).
$$
当 $h\le1$ 时，$j\ge1$ 有 $b_j\le e^{1/4}j!8^{-j}u^{j(j-1)}$。右边从首项起相邻比不超过 $1/16$，所以 $2\sum_{j\ge1} b_j<1$，另一密度处处正。乘回自旋权并归一，只改变混合参数的概率。因此在每个 $[k]$ 内，加自旋相互作用后的条件律 $\mu_k$ 是强度恰为 $h$、任意逐点方向的 XY 场的概率混合。下文按加过自旋权后的 $[k]$ 边缘 $\pi$ 作平均，$\mu=\int\mu_k\,d\pi$。

## 角角色的夹逼

记 $C_0(q)$、$C_h(q)$ 分别为同一有限周期 XY 在零场及齐向正场 $h$ 下的角角色矩，$M_L(h)$ 是后者的单点纵磁化。则
$$
  |\mu_k(e^{i q\cdot\theta})|\le C_h(q),\qquad
  0\le C_0(q)\le\mu(e^{i q\cdot\theta})\le C_h(q).
                                                                    \tag{7}
$$
第一式由[任意角比较 (2)](../../../ising-to-o-n/work/continuity/order.md#正边界的极端性与四单位电荷)，把场看成固定角的外标签。第二式的下界由 $K(D\theta)$ 的非负 Fourier 系数、反号对称及[零场两余弦的 Ginibre 不等式](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)给出。

对总荷零、$\sum|q_x|\le d$，有
$$
               C_h(q)-C_0(q)\le C_d M_L(h)^2.
$$
这是[正场幽灵路径](../../../ising-to-o-n/work/ising-iii/lift.md#有界偶读数与远磁词)中尚未把场送至无穷时的估计。固定标签依次抽路，不触及幽灵点的贡献至多为零场矩，触及时至少有两条触点路，每条付一次 $M_L(h)$。若总荷非零则至少触一次，故 $C_h(q)\le C_d M_L(h)$，而 $C_0(q)=0$。于是对于每个 $q$，
$$
   \left\|\mu_k(e^{i q\cdot\theta})-C_0(q)\right\|_{L^2(\pi)}
      \le \sqrt{C_h(q)^2-C_0(q)^2}\le C_d M_L(h).                  \tag{8}
$$
第一步将平方展开并用 (7)，也控制了任意偏置造成的虚部。

温度范围内最大零场磁化为零。这由[自由二点的衰减](../../../ising-to-o-n/work/infrared/scale.md#结论与临界点)及[两边界不变量相等](../../../ising-to-o-n/work/continuity/order.md#结论)得到。沿环面耗尽，零场角矩因此趋于[唯一平移不变态](../../../ising-to-o-n/work/continuity/state.md#平移不变-gibbs-态)的相应自由矩；只在这一步用到状态识别。齐向正场先固定 $h>0$ 取体极限，再由[包括端点的圆周幂界 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/circle.md#结论)得
$$
          \lim_{L\to\infty} M_L(h)\le C h^{1/33}
                        \le C' e^{-1/(792c)} .                     \tag{9}
$$
所用邻近研究结论均按其陈述引用，仍待复核。若只知正场磁化连续趋零，(8) 仍给相应定性近似，或可在每个格距进一步减小 $g$。

最后在 (4) 令 $B=0$，沿 $A$ 求 $p$ 个单边导数再置零。所得插入是 $e^{iq\cdot\theta}$ 乘[有限接触多项式](../current/start.md#扭转响应与角流的区别)，总角次数至多 $d+2p$，系数绝对和只依赖 $p,\beta_\chi$。用 (8)–(9) 后即得 (2) 的 $I$ 版。再用 (6) 完成证明。此论证先在任意固定格距取环面极限，不要求整个大环面内都不出现误舍入。
