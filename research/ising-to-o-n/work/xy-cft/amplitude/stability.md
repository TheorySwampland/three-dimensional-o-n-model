# 全磁窗与真实开路的降温稳定区间

**研究推导，待复核。** 取三维最近邻自由 XY 的 $\beta_\chi$。用[临界二荷三点的相对幂降](../drift/cone.md#全部方向和全部远腿的相对幂降)控制普通桥在有界区域的平均步数。这样可在**全部格距**同时扰动每个普通耦合，保留所有有界密度体积磁窗的极限，且在比观测窗大一个任意小幂的区域以外可以完全删边。再用[下侧的相对二荷界](near.md#结论)，给出全部亚临界磁化率的倒数在临界点附近的局部变化率。

## 两端开路

记 $G(x,y)=\langle z_x\bar z_y\rangle_{\beta_\chi}$，$X_R=\sum_{x\in Q_R} G(0,x)$，$A_R=X_R/R^3$，$Q_R=[-R,R]^3$。以 $\mu^J_{uv}$ 表[普通单份流的开迹](../../large-charge/twotrail.md#一条和两条开迹的权)未归一测度，质量为对应的复二点。可保留该文的全部路径振幅标记。总变差范数取绝对质量之和。

取 $L\ge4$，$R\ge2$，自由图耦合 $0\le J_e\le\beta_\chi$，只要求 $Q_{LR}$ 的内边有
$$
                         \beta_\chi-J_e\le t .
$$
令 $f$ 是 $Q_R$ 内的概率，逐点至多 $C_0/R^3$，$v\in Q_R$ 可任取。下文有只依赖模型的 $\tau>0$ 使
$$
   \boxed{\quad
     \sum_{u} f_u\|\mu^J_{uv}-\mu^{\beta_\chi}_{uv}\|_{\rm TV}
             \le C A_R\,[L^{-1}+t L^2 X_R R^{-\tau}].
   \quad}                                                            \tag{1}
$$
右端常数还可依赖 $C_0$。某些 $J_e=0$ 时直接删去该边。

事实上对留在 $Q_{LR}$ 中的任一给定开路，步数为 $D$，由[逐路径真空比较](../channel/potential.md#用另一路作测试)，减小全部耦合时真空配分比不减，显式步系数之比至少为 $(1-t/\beta_\chi)_+^D$。两测度总质量按 Ginibre 单调，故差的总变差至多为
$$
     2\mu^{\beta_\chi}_{uv}\{\text{退出 }Q_{LR}\}
       +\frac{2t}{\beta_\chi}\int
               \#\{\text{起点在 }Q_{LR}\text{ 的步}\}\,
                                  d\mu^{\beta_\chi}_{uv}.
$$
第一项由[触面镜像 (2)](../drift/image.md#不损失的方向)及[滑动红外](../../infrared/scale.md)至多 $C A_R/L$。这些全格测度也可先在自由盒中比较后穷竭，所用的标记只随路径顶点分布，条件于固定路径的配分比有极限，固定盒内的步列由阶乘因子控制。对较小耦合时离开任意大盒的统一紧性，亦可用[任意削弱的短腿界](../axis/return.md#改变一条边)。

对第二项按[一访及重数 (6)](../../large-charge/twotrail.md#单点次数与访问概率)，每个 $x$ 的期望次数至多为 $C H_{uv}(x)$，$H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle$。用二荷三点的相对幂降，
$$
     H_{uv}(x)\le C[G_\epsilon(u,x)G(x,v)+G(u,x)G_\epsilon(x,v)],
       \qquad G_\epsilon(i,j)=G(i,j)(1+|i-j|)^{-\epsilon}.
$$
对任意盒平移，$G$ 的半径 $l$ 行和至多 $C X_l$，$G_\epsilon$ 的相应行和至多 $C l^{-\tau}X_l$。后者只需将小于 $l^{1/4}$ 的距离用 $X_{\lceil l^{1/4}\rceil}\lesssim l^{1/2}$，其余用幂降，且 $X_l\gtrsim l$。所以对 $u$ 按 $f$ 求和后两项总和至多
$$
                C R^{-\tau} A_R X_{LR}
                          \le C L^2 R^{-\tau} A_R X_R .
$$
这证明 (1)。若仍从临界图开始，允许全部耦合在 $Q_{LR}$ 外任意降低，费用只来自原临界路的退出。

## 固定任意磁阶

在两份待比较的单图中各插入 $k$ 枚正腿与 $k$ 枚负腿，每一腿在 $Q_R$ 内按逐点至多 $C_0/R^3$ 的概率独立取位置，保留全部位置、每一正腿所接负腿、实际开迹和振幅标记。按各自的真空配分作分母，所得测度记为 $\Pi_J,\Pi_{\beta_\chi}$。则
$$
     \boxed{\quad
         \|\Pi_J-\Pi_{\beta_\chi}\|_{\rm TV}
               \le C^k k!\, A_R^k[L^{-1}+t L^2 X_R R^{-\tau}] .
     \quad}                                                          \tag{2}
$$
这里 $C$ 不依赖 $k$。一组步列放在同一张图上时，逐步显式因子和真空配分比的比较仍成立。每一次退出或每一个被计的步，先指定它所处的那一条开迹，按[多迹抽取](../../large-charge/twotrail.md#一条和两条开迹的权)首先抽此迹。当它连接给定的正负腿，其余标签在削弱后的图上的矩至多为未削弱图的同一矩，故位置加权后按[复 Wick 上界](../../loop/overlap.md#极点以内)至多 $(k-1)!(C A_R)^{k-1}$。有 $k^2$ 种腿对，额外的 $k$ 可吸入 $C^k$。再对所选迹使用 (1) 证明中的两项估计即得。这里没有假定同图上的多迹独立。

因此对任一 $0<\zeta<\tau$，取 $t\le R^\zeta/X_R$、$L=R^\lambda$，$0<2\lambda<\tau-\zeta$，则 $A_R^{-k}$ 归一后的 (2) 右端有固定幂降。$L$ 更大时可将内边要求限制在这个较小盒上。用实坐标的复展开，任意固定多个以 $\sqrt{A_R}$ 归一的有界密度磁窗，其任意固定联合矩差均以此幂趋零。奇数阶或总荷不平衡的项本来就是零。用同一 Wick 上界求和，各有限组磁窗的矩母函数在参数的复紧集上一致有同样的差界。因此这种降温和局部删边保持原有的磁场有限维子列极限。这里允许位置依赖的确定耦合，也可在与自旋抽样独立的随机环境条件下应用。

## 近临界可和侧

对 $\beta_\chi/2\le b<\beta_\chi$、$d=\beta_\chi-b$，令
$$
   \chi_b(v)=\sum_x e^{v\cdot x} G_b(0,x),\qquad v\in\mathbb R^3 .
$$
这里用点积归一化，$v=0$ 时与单分量磁化率相差因子二。只在 $\chi_b(v)<\infty$ 时使用该参数。取 $b'\in[\beta_\chi/2,b]$。有某个固定 $\kappa>0$，
$$
 \boxed{\begin{aligned}
   \sum_x e^{v\cdot x}\int D\,d\mu^b_{0x}
                   &\le C d^\kappa \chi_b(v)^2,\\
   0\le \chi_b(v)-\chi_{b'}(v)
                   &\le C(b-b')d^\kappa\chi_b(v)^2,\\
   0\le \chi_{b'}(v)^{-1}-\chi_b(v)^{-1}
                   &\le C\int_{b'}^b(\beta_\chi-u)^\kappa\,du .
 \end{aligned}}                                                       \tag{3}
$$
$D$ 是整条普通开迹的实际步数。上界不要求 $v$ 到指数矩收敛域边界有固定距离。

取[任意真实远腿的相对二荷界 (1)](near.md#结论)的 $\epsilon$，记 $\omega_d(z)=(1+\min\{|z|,d^{-1}\})^{-\epsilon}$。与上文一样，按一访及重数对经过的位置求和，第一行左边至多为
$$
                  C\chi_b(v)\sum_z e^{v\cdot z}\omega_d(z)G_b(0,z).
$$
选择[小盒的真实核 (4)](near.md#在一枚小盒保留真实远腿)中的 $L$ 为 $c d^{-1/5}$，得 $s\gtrsim d^{-\gamma}$ 对某个固定 $\gamma>0$ 成立，且 $G_b(0,s e_i)\gtrsim s^{-2}$。由 Ginibre 三角式 $G_b(0,ns e_i)\ge G_b(0,s e_i)^n$，$\chi_b(v)$ 有限蕴含 $|v_i|\le C\log(2s)/s$。该三角式也可直接在两份流叠加中反转从中继点出发的一条迹，见[点积三角比较](../../infrared/charged.md)。

取 $0<q<\min(\gamma,1/2)$。$|z|\le d^{-q}$ 时指数权一致有界，行和至多 $C d^{-2q}$，而 $\chi_b(v)\ge\chi_b(0)\gtrsim d^{-1}$，末步可用[亚临界磁化率下界](thermal.md#结论)。其他位置有 $\omega_d(z)\le C d^{q\epsilon}$。故可取 $\kappa=\min(1-2q,q\epsilon)$，证明第一行。远离临界的紧区间只须用 $\omega_d\le1$。

整条路径的逐步比较给第二行。亦可在有限盒里先用 $b$ 的全格三点上界，再对固定位置的二点送穷竭，最后求和。对第三行，在 $[b',b]$ 上先由第二行和 $\chi_u(v)\le\chi_b(v)$ 得到连续性。把区间细分，每段应用第二行并除以两端的 $\chi(v)$ 之积。因网格趋零时所有相邻比一致趋于一，Riemann 和给出第三行。特别地，$\chi_b(v)$ 对逆温度的上导数至多为 $C d^\kappa\chi_b(v)^2$。在 $v=0$ 时让 $b$ 从左趋于 $\beta_\chi$，得 $\chi_{b'}(0)\gtrsim(\beta_\chi-b')^{-1-\kappa}$。
