# 指定三个整数周期后的高层窗口

**研究推导，待复核。** 在齐次无荷 GG 模型中加强[恒磁源窗口](../convex/precision.md)。先给定全部三个整数周期，再截断。即使平均曲率与原加窄窗口同阶，仍可对条件概率取格距的任意固定幂精度。

## 结论

固定原 GG 处方和实紧质量段，物理格距为 $a_j=d5^{-j}$，$g_j=e\sqrt{a_j}$，$\ell_j=-\log g_j$。在 $N>h$ 层最细环面上用[增广正律](../convex/packing.md)，边长 $R$、体积 $V=R^3$ 均以物理单位计。记 $K$ 为三向整数周期，$\mathbb P_k$ 为给定 $K=k$ 后归一的律，$\mathbb P$ 为全周期零外源律。用 $X_j$ 表真粗面角除以 $g_j$，三个方向按星号定向，$Z_j$ 为真实复标量。定义
$$
      B=k/R^2,\qquad
      \mu_j=\frac{2\pi}e a_j^{3/2} B,\qquad
      W_j=X_j-\mu_j .
$$
由[真面平均](../convex/packing.md#一份同时的面惩罚)，$\mu_j$ 恰为逐方向的均值，$W_j$ 闭且三周期全零。$E_j$ 为[原空结构高层成功事件](../convex/descent.md#结论)，含最细真面的主支、全部 $i>j$ 的活动窗与 $j$ 层终点窗 $\mathcal W_j$。取
$$
    E_j(k)= E_j\cap
       \{\|Z_j\|_\infty\le\ell_j^2,\quad
                    \|W_j\|_\infty\le C_*\ell_j^{11/2}\}
                         \qquad (j<N).
$$
给定 $M>0$ 和 $D<\infty$，按[任意幂精度的参数顺序](../convex/precision.md#求和与参数次序)重选锐窗。存在 $C_*,C_M<\infty$，使 $h$ 充分大、$N>h$、每层充分大的共同容许环面上，同时有
$$
 \boxed{\qquad
       \mathbb P_k(E_h(k))\ge\exp[-C_M V a_h^M]
              \quad\text{当}\quad
                   |B|\le D a_h^{-3/2}\ell_h^6 .
       \qquad}                                                     \tag{1}
$$
体积门槛可依赖 $N$，常数可依赖 $D$ 与质量段。重选的是分析用的窗口，原配平与原物理模型保持不变。若只取原来的固定锐窗，则按其[密度精度](../diagonal/cut.md#有效密度)取一个充分小的固定 $M>0$ 即可。

## 指定周期下的理想标量

令 $\widetilde Z_i$ 是[按实扫面生成的理想标量](../guard/half.md#实面提升与角字符)。先证对任意 $k\in\mathbb Z^3$、$h\le i\le N$，
$$
 \mathbb P_k\{|\widetilde Z_i(x)|>\ell_i^2\}
                   \le C e^{-c\ell_i^3},\qquad
 \mathbb E_k |\widetilde Z_i(x)|^8\le C\ell_i^{16}.               \tag{2}
$$
这里只需多项式矩上界配合指数尾。

**比到零周期。** 取[带振幅的角字符](../guard/charge.md#带振幅的角字符)的两副本，将第一份周期固定为 $k$，第二份固定为 $0$。在[周期和差变量](../diagonal/winding.md#谐和部分与双副本)中，整数和表与差表均闭、周期均为 $k$，在给定共同奇偶表后独立求和。键折回只加整数余边界。因而对半径的任一非负整数幂单项式 $A$，整数键表 $b'$、实面表 $v$ 与实数 $\alpha$，仍有
$$
  \mathbb E_k A(\rho)\cos(Y+\alpha)
                  \le \mathbb E_{K=0} A(\rho)\cos Y ,
        \qquad Y=(b',b)+(v,F_N).
$$
这里 $b$ 为最细径向规范键角，$F_N$ 为最细真面角。确实，和差两角各加 $\alpha/2$，两份余弦相减的余弦乘积项带 $A(\rho)-A(\rho')$，正弦乘积项带 $-A(\rho)-A(\rho')$。交换逐站半径后，前项只留奇数个跳跃正弦对，后项只留偶数个。两列角积分相同，故均为非正系数乘实平方。取 $\alpha$ 还可控制第一份复字符的绝对值。由[高斯噪声积分后的正系数展开](../guard/half.md#理想模长的乘积序)，对所有非负整数 $p$，
$$
             \mathbb E_k|\widetilde Z_i(x)|^{2p}
                  \le\mathbb E_{K=0}|\widetilde Z_i(x)|^{2p}.
                                                                    \tag{3}
$$
同一证明也可同时插入有限个理想模长的偶次幂。

**消去零周期事件的多项式损失。** 由[谐和上界](../insertion/burden.md#在整张表上比较原子)，$p_0^{-1}=\mathbb P(K=0)^{-1}\le C(1+V)^{1/2}$。固定 $0<\delta<1$，取 $p=\lfloor c_0\ell_i^3\rfloor$，$c_0$ 足够小。平移 $x$ 取出 $m\ge cV$ 个同方向、物理间距充分大的粗站 $x_r$，令
$$
          U_r=\left(\frac{|\widetilde Z_i(x_r)|^2}
                                     {\delta^2\ell_i^4}\right)^p .
$$
[稀疏理想矩 (10)](../guard/sparse.md#用理想读数返回正半轴)给全周期律上任意子集 $I$ 的 $\mathbb E\prod_{r\in I}U_r\le 2^{|I|}$。减小 $c_0$ 时可直接将该页估计中所用的整数幂取为 $2p$，再用 Cauchy–Schwarz，因而也有 $\mathbb E U_r^2\le 2$。该处若先给定更高的整数幂，使用幂平均即可。

固定 $K=0$ 后理想标量模长的边缘仍按粗格平移不变。对 $\theta=V^{-3/4}$，用 Jensen、乘积展开与 $\log(1+y)\ge y-y^2/2$ 得
$$
 \begin{aligned}
  m\theta\left(\mathbb E_{K=0} U_1
             -\tfrac\theta2\mathbb E_{K=0} U_1^2\right)
      &\le \log\mathbb E_{K=0}\prod_r(1+\theta U_r)\\
      &\le \log p_0^{-1}+m\log(1+2\theta).
 \end{aligned}
$$
故 $\mathbb E_{K=0} U_1\le 2+O(V^{-1/4}\log(2+V))$，其中二阶项只用 $\mathbb E_{K=0}U_1^2\le2p_0^{-1}$。由 (3) 和 Markov 得 (2)，八阶矩由幂平均得到。这里使用齐次质量的平移不变性，未在任意非齐次质量表上声称 (2)。

对所有层同时作[标量整数平移及编码](../convex/packing.md#预先限制所有理想标量)。以 $\mathcal S_{h,j}$ 表 $h\le i\le j$ 全部理想标量模长不超过 $\ell_i^2$。该换元只改标量，严格保持 $K=k$。由 (2)，每个被标记坐标及其有限邻域的预期代价至多 $C(1+\ell_i)^8 e^{-c\ell_i^3}$，格点密度 $a_i^{-3}$ 可吸收。Jensen 后求和编码权即得
$$
             -V^{-1}\log\mathbb P_k(\mathcal S_{h,N})
                                  \le C e^{-c\ell_h^2}.           \tag{4a}
$$

## 同一事件内的面惩罚

取
$$
   \Omega_N=\mathcal S_{h,N},\qquad
   \Omega_j=E_j(k)\cap\mathcal S_{h,j}\quad(h\le j<N),\qquad
   \delta_j=-V^{-1}\log\mathbb P_k(\Omega_j).
$$
起始的 (4a) 只到 $\ell_h$。若从 $N$ 到 $h$ 放大这一项，会失去一致性。下面把[局部试探](../convex/dyadic.md#多个不交试探)的像修回 $\Omega_j$ 本身，因而估计不含 $\delta_j$。

固定 $j>h$，先假设 $\mathbb P_k(\Omega_j)>0$。省略 $j$，记 $\ell=\ell_j$、$g=g_j$、$W=W_j$，
$$
    L=\ell^5,\quad \Lambda=\ell^{15/4},\qquad
    B_b(W)=\sum_p b(|W(p)|-b)_+ .
$$
这里 $b$ 是正阈值，$B_b$ 为面惩罚。记 $\eta_j V$ 为[折叠作用的对数密度误差上界](../convex/descent.md#从一层停止到下一层)，$\eta_N=0$。要证
$$
      \frac1V\mathbb E_k[B_L(W)\mid\Omega_j]
                       \le C\big(\eta_j+e^{-c\ell^{5/4}}\big).
                                                                    \tag{4}
$$

**比较的坐标。** 当 $j<N$，在 $E_j$ 上积分掉所有更细标签。保留 $j$ 层键与标量、$j-1$ 至 $h$ 的全部理想标量坐标，较粗的键和真面按实扫面确定。在这一层，周期条件只读 $j$ 层主角，较粗条件 $\mathcal S_{h,j}$ 也只读上述坐标。除去同一个常数及 $\exp(\pm\eta_j V)$ 范围内的因子，参考体积下的密度 $p$ 是 $e^{-V_j}$ 乘全部较粗的理想高斯核。最细层另保留整数面，用原作用。比较只在同一层的这套坐标上进行。

若只变动 $m$ 枚以内的键、面，所有标量坐标不动，则较粗高斯核的负对数增量至多 $C\ell^5 m$。这是[高斯核支撑计数](../convex/descent.md#修复的像与高斯核)，每个较粗层只影响 $Cm$ 枚因子，标量全受限，输运相位模一。令 $\mathcal M$ 是[折叠 Maxwell 面核](../convex/coarseform.md#纯角二次型)，最细层用单位核。它平移不变，故 $\mathcal M\mu_j$ 为常量，每份恰当增量 $\Delta$ 都满足
$$
               (\Delta,\mathcal M X_j)=(\Delta,\mathcal M W).
$$
所有二次能差可在中心化面上计算。其余站项的改变至多 $C\ell^7m$，按[能量之差](../convex/coarseform.md#能量之差)对两份实际输入各用标量上界。只需 $|\mu_j|\le C_D\ell^6$ 及改变前后的输入都在原窗口内。最细层直接用跳跃项。

**回到加窄窗口的换元。** 取 $j<N$，设中间表的中心化面为 $Y$，$\|Y\|_\infty\le C\ell^6$，保留 $K=k$ 和全部标量限制。对 $Y$ 用[闭面修复](../convex/surgery.md#在多个阈值中选一个)，基准阈值 $4L$，取
$$
        u=16L\,2^r,\qquad
           0\le r\le\lfloor\tfrac14\log_2\ell\rfloor .
$$
所得中心化面 $Y'=Y+dw$ 的上确界至多 $Cu\le C\ell^{21/4}$，因而新表在 $\Omega_j$ 中。这里和以下的窗口检查，实际曲率总为 $g(\mu_j+Y')$，绝对值至多 $C_D g\ell^6$，径向实代表至多 $C_D g\ell^7$，由[活动窗余量](../convex/descent.md#修复的像与高斯核)适用。三个周期严格保持。写 $m'$ 为改动的键、面记录数，$y,y'$ 为相应的整份坐标。由前段和[恰当方向的下界](../convex/coarseform.md#在恰当方向保留下界)，
$$
 \begin{aligned}
      \log\frac{p(y)}{p(y')}+\ell^2m'
        &\le C u^2 m'-c\|Y'-Y\|_2^2\\
        &\le \gamma_j B_{4L}(Y),\qquad
                         \gamma_j=C\ell^{-\beta},\quad \beta>0.     \tag{5}
 \end{aligned}
$$
第一行用 $\|\mathcal M Y'\|_\infty\le Cu$，故未将 $|\mu_j|^2m'$ 算入代价。第二行选择了这组阈值中的一个。所引多阈值证明以 $2^{\beta_0 r}$ 作未归一权，用负项抵消远高于阈值的正项。只把其最大编号改到 $\lfloor(\log_2\ell)/4\rfloor$，权重总和仍至少为 $c\ell^{\beta_0/4}$，故可取 $\beta=\beta_0/4$。

按[记录编码](../convex/descent.md#面代价与编码)，每份记录下的换元只是固定的 Haar 平移，记录的 $e^{-\ell^2m'}$ 总和至多 $\exp(CVe^{-c\ell^2})$。原像数量由记录控制，不需把回修当作单射。此处暂不使用最细层的回修。

**试探和回修合成。** 用[振荡试探 (1)](../convex/oscillation.md#结论)的 $D_Q(W)$ 与 $D^*(x)$，$j<N$ 用 $T=\ell^{1/4}$，$j=N$ 用 $T=\infty$。对 $s\ge\Lambda$ 及不交立方族 $Q_i$ 置 $m=\sum_i |Q_i|$。若每个 $D_{Q_i}(W)>s$，由[半径一半的网](../convex/dyadic.md#多个不交试探)可在至多 $5^{3m}$ 份候选中选出一份 $\psi=\sum_i\psi_i$，满足
$$
      (\psi,\mathcal M W)> sm/2,\qquad
      \|\psi\|_2^2\le m,\qquad \|\psi\|_\infty\le T .
$$
每份候选有固定实原始势，键和面均支在所给立方中。取小常数 $\alpha>0$，将中心化面 $W$ 平移为 $Y=W-\alpha s\psi$，记原坐标为 $x$，新坐标为 $y$。在 $j<N$ 时 $s\le C\ell^{11/2}$，因为 $\|\mathcal M W\|_\infty\le C\ell^{11/2}$。故 $\|Y\|_\infty\le C\ell^{23/4}$，中间表仍在原窗口内。在 $j=N$ 时整数面随主支折回同时平移，不限制真面。上述能量比较给
$$
   \log\frac{p(x)}{p(y)}
       \le -\tfrac\alpha2 s^2m+C\alpha^2s^2m+C\ell^7m
       \le -c_0 s^2m .
$$
最细层 $y$ 已在 $\Omega_N$，无须回修。其余层将 $y$ 按 (5) 回修。逐面有
$$
       B_{4L}(Y)\le C B_L(W)+C\|Y-W\|_2^2 .
$$
确实只在 $|Y(p)|>4L$ 处有贡献。若 $|W(p)|\ge |Y(p)|/2$，由第一项支付，其余位置由第二项支付。因此取 $j$ 充分大，$C\gamma_j\alpha^2s^2m$ 可由 $c_0s^2m/2$ 吸收。固定 $\lambda_j=C'\ell^{-\beta}$，$C'$ 足够大，则合成换元给
$$
       p(x)e^{-\lambda_j B_L(W)}
                \le p(y')\exp(-c_1s^2m-\ell^2m') .
$$
最细层取 $y'=y,m'=0$。每份网点和记录下可逆，像点仍在 $\Omega_j$。故换回真实密度时两端合付 $2\eta_j V$，网点数由 $s^2m$ 吸收，得到
$$
 \mathbb E_k\left[
   e^{-\lambda_j B_L(W)}
       \mathbf1_{\{D_{Q_i}(W)>s\ \forall i\}}
                   \mid\Omega_j\right]
     \le \exp\{V(2\eta_j+Ce^{-c\ell^2})-c_2s^2m\}.                \tag{6}
$$
分母 $\mathbb P_k(\Omega_j)$ 在这里恰消掉。关键是有权重的回修允许将试探像约束在同一个事件内，较粗标量限制在两步中都保留。

**吸收面惩罚。** 取 $b_j=V^{-1}\mathbb E_k[B_L(W)\mid\Omega_j]$。由[不交见证立方的选择](../convex/dyadic.md#从试探到振荡)，对 $\{D^*>s\}$ 可选体积至少为其点数固定比例的不交子族。对所有子族合用 (6)，空族也计入。对充分小的 $c_3>0$ 得
$$
    \mathbb E_k\left[
      \exp\{c_3s^2\#\{D^*>s\}-\lambda_j B_L(W)\}
                                      \mid\Omega_j\right]
                     \le\exp\{V(2\eta_j+Ce^{-c\ell^2})\}.
$$
这里所有立方的额外对数损失至多 $C V a_j^{-3}e^{-c s^2}$，已吸入右端。**先用 Jensen**，再用[振荡控制 (2)](../convex/oscillation.md#结论)，对 $s\ge C_0\Lambda$ 得
$$
     \mathbb E_k[\#\{W^\#>s\}\mid\Omega_j]
       \le \frac{CV}{s^2}
                    (\eta_j+e^{-c\ell^2}+\lambda_j b_j) .
$$
从此处起用[均值振荡到绝对值的二进估计](../convex/dyadic.md#从振荡到绝对值)，根盒均值正好为零。具体在 $v\ge L$ 时由该页 (4) 迭代得
$$
   \mathbb E_k[\#\{|W|>v\}\mid\Omega_j]
     \le C V a_j^{-3}e^{-c v/\Lambda}
       +\frac{CV}{v^2}(\eta_j+e^{-c\ell^2}+\lambda_j b_j).
$$
从 $L$ 到无穷积分再乘 $3L/V$，因 $L/\Lambda=\ell^{5/4}$ 得
$$
          b_j\le C(\eta_j+e^{-c\ell^{5/4}}+\lambda_j b_j).
$$
最细层的 $b_j$ 由有限格高斯尾有限，其他层已有截断。增大 $h$ 吸收最后一项，证得 (4)。

## 降到终点

从 $\Omega_j$ 到 $\Omega_{j-1}$ 只用 (5) 的修复，直接取 $Y=W$，不作试探。最细层也作这一步，允许旧真面任意，取新真面为主支。按[面整数的记录](../convex/descent.md#面代价与编码)另付改变面集 $A$ 上的旧整数平方和。因 $|db|\le4\pi$ 且 $g|\mu_j|=o(1)$，其值至多
$$
      C(1+g^2 u^2)m'+C g^2\|Y'-W\|_2^2 ,
$$
由二次能差的负项及 (5) 的第一行吸收。编码求和界保持不变。

新表的全部标量坐标均未动，实际面角至多 $C_D g\ell^6$。主支和活动窗口由前述余量通过。粗一层面平均将 $\mu_j$ 恰送到 $\mu_{j-1}$，故新的 $W_{j-1}$ 上确界至多 $5^{3/2} C\ell_j^{21/4}\le C_*\ell_{j-1}^{11/2}$。所用实扫面与实际粗化相合，标量坐标及更粗高斯核仍在同一正积分中。因而像的积分放宽到 $\Omega_{j-1}$ 后，只增不减。这是[同高度换元后再放宽的方向](../convex/descent.md#从一层停止到下一层)，没有将两个高度的密度作逐点商比较。

由 $B_{4L}(W)\le4B_L(W)$，(5) 和编码给
$$
  \mathbb E_k\!\left[\mathbf1_{\Omega_j}
                         e^{-4\gamma_j B_L(W)}\right]
          \le e^{V(2\eta_j+Ce^{-c\ell_j^2})}\mathbb P_k(\Omega_{j-1}).
$$
于是下一个事件仍有正概率。按 $\Omega_j$ 归一用 Jensen，再代 (4)，得到
$$
     \delta_{j-1}\le\delta_j+C(\eta_j+e^{-c\ell_j^{5/4}}).
$$
由 (4a) 起逐层相加。选取[锐窗的密度误差](../diagonal/cut.md#有效密度)使 $\eta_j\le C_M a_j^M$，几何求和并吸收其余指数尾即得 (1)。若固定原窗，记其参数和衰减率为 $K_0,\gamma_0$，取 $0<M<\gamma_0K_0/400-3$ 即足。

**对实恒源。** 在实紧源段内，按 $e^{RH\cdot K}$ 倾斜后，给定 $K$ 的律仍为 $\mathbb P_k$。由[恒源下的周期尾](../convex/packing.md#一份同时的面惩罚)，可用固定密度上界使至少一半概率落入其内。对这些周期同时用 (1)，因 $|\mu_h|=O(a_h^{3/2})$，可放宽到 $|X_h|\le C_*\ell_h^6$ 的原加窄窗。每体积误差多 $\log(2)/V$，体积充分大即可吸收。这样也给[恒源窗口](../convex/precision.md#结论)一个直接证明。
