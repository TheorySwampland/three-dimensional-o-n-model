# 可见伸缩的完整联合密度展开

**条件推导，待复核。** 三维零场自由 XY 在 $\beta_\chi$ 的伸缩协变磁场子列，$1<q=2\Delta<2$，无接触，分量二点 $\delta_{ij}|x-y|^{-q}$。假设[标准柱曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)一致有界。本页把[可见双线性谱](../separated/spectrum.md#直接插值行列式)从事先分别选定内、外测试，提升到完整条件律和真实乘积律下的联合密度。未要求磁场保留壳 Markov 性。

## 展开

令 $b=256$，$s=b^{-n}$，$X_s$ 为单位球内的 $s^\Delta\Phi(s\,\cdot)$，$Y$ 为半径 $256$ 球外的全部真磁场。真实边缘记为 $\mu,\nu$，不随 $n$ 改变。令
$$
         D_n=\frac{d\mathcal L(X_s,Y)}{d(\mu\otimes\nu)} .
$$
对任意 $0<\rho<1$，有
$$
  \boxed{\quad
       D_n=\sum_{|\lambda|\ge\rho}\sum_{j=0}^{h_\lambda}
                    \lambda^n n^j C_{\lambda,j}+O(\rho^n).
  \quad}                                                           \tag{1}
$$
根、阶数与原来的双线性展开相同。各 $C_{\lambda,j}$ 为有限和 $\sum_\alpha f_\alpha(x)g_\alpha(y)$，每个因子有全部固定阶真矩。余项可在每个下列空间中取，常数允许依赖所取空间：
$$
        L^r(\mu\otimes\nu),\qquad 1\le r<2,
        \qquad
        L^p(\nu;L^1(\mu)),\qquad 1\le p<\infty ,
$$
或交换两端的混合范数。后一种给出条件全变差，条件之后才在内端测试上取上确界。更一般地，若 $1\le t<2$、$1\le p<\infty$、$1/t+1/p>1$，还可用 $L^p(\nu;L^t(\mu))$ 及其对偶方向。

### 有限秩项的可积性

用[两端不同指数的展开](../separated/critical.md#可见配对的两个不同范数)，输入可取 $L^u(\mu),L^v(\nu)$，其中 $1<u,v<\infty$、$1/u+1/v<1$。不同范数下的所有非零项在有界测试上相同。事实上，若有限个指数多项式之差为 $O(\delta^n)$，对每个模严格大于 $\delta$ 的根，由最大模、最高次数依次取相位平均可得系数差为零。这里先把截断降到所看根模以下。有限范数中的有界函数稠密，故各系数秩也相同。

固定一个秩 $d$ 的非零系数 $C$，选有界的 $F_i,G_j$ 使 $M_{ij}=C(F_i,G_j)$ 为 $d$ 阶可逆矩阵。则
$$
                   C(F,G)=C(F,\mathbf G)M^{-1}C(\mathbf F,G).
$$
固定右测试有界，可取 $u$ 任意接近一，故左因子在任意有限阶中都有密度。固定左测试同理。得到所称的有限和表示。

### 从矩形配对到全变差

暂取很小的 $\delta>0$，记 $H_n$ 为 (1) 右端在阈值 $\delta$ 的有限和。按矩形测试，
$$
         \sup_{|F|,|G|\le1}
          \left|\int FG(D_n-H_n)\,d\mu d\nu\right|
                           \le C_\delta\delta^n .                    \tag{2}
$$
常数根为 $1$，系数恰为密度一。其它根均严格小于一，由[奇偶两部分的有界测试估计](../separated/spectrum.md#直接插值行列式)。因此 $H_n$ 在每个固定有限阶中一致有界。

对两端任意有限划分，记 $D_n,H_n$ 所得的各格质量矩阵为 $M,B$。$B$ 的秩至多为一个与 $n$ 无关的 $d_\delta$。由[多层低秩近似](rank.md#结论)，存在秩小于 $N$ 的 $A$，使
$$
            \sum|M-A|\le\epsilon_N
                             =C e^{-c(\log(1+N))^{3/2}} .
$$
这里外端可远于规定球任意多，先用内端的单位作比例放缩，再把远端记录当成外部的子记录即可。对 $A-B$ 应用[秩与矩形测试](turn.md#允许真正的联合测试)，得
$$
         \sum|M-B|\le\epsilon_N+
                      (N+d_\delta)(\epsilon_N+C_\delta\delta^n).
$$
取 $N=\lceil 2^n\rceil$，矩形代数逼近所有可测集，故
$$
                      \|D_n-H_n\|_1\le C_\delta (2\delta)^n .        \tag{3}
$$
只关心指数余量时，任意负幂的统一低秩误差已经足够。

### 截得更深再插值

由[断口倒密度 (3)](bridge.md#真角与真磁场)，$D_n$ 在每个 $L^{r'}(\mu\otimes\nu)$，$r'<2$，一致有界。与 (3) 插值，可在任意 $r<r'<2$ 取得 $C(2\delta)^{c n}$ 的误差，$c=c(r,r')>0$。另一方面 $D_n$ 在 $L^\infty(\nu;L^1(\mu))$ 范数为一，故对误差在 $L^p(\nu;L^1(\mu))$ 可与任何更高固定 $p'$ 插值。以上两种结论按混合范数 Hölder 继续插值，得到开区间 $1/t+1/p>1,\ t<2$ 的断言。具体可在倒数指数平面取 $(1/r',1/r')$ 与 $(1/p',1)$ 的线段，再降低任一阶数。

每次先把 $\delta$ 取足够小，使最后的误差为 $O(\rho^n)$。将 $\delta\le|\lambda|<\rho$ 的有限多项合回误差中，因所有系数本身有任意阶矩，仍为 $O(\rho^n)$。这避免了在最后要读出的指数上作任何插值损失。

## 最低项

设 $\mathcal J$ 表内端的整体自旋反号，$\mathcal P$ 表内端两个实分量各自反号的群平均，$\mathcal R$ 表过球心的一张空间镜面。由[秩二投影及镜奇幂](../separated/spectrum.md#直接插值行列式)，有某个 $\eta>0$ 使
$$
 \begin{aligned}
      D_n &=1+s^\Delta Z+O(s^{\Delta+\eta}),\qquad
            Z(x,y)=\sum_{j=1}^2\Gamma_j(x)\Lambda_j(y),\\
      \tfrac12(1+\mathcal J)D_n-1&=O(s^q),\\
      (1-\mathcal R)\mathcal P D_n&=O(s^{q+1}).
 \end{aligned}                                                     \tag{4}
$$
这里 $\Gamma_j,\Lambda_j$ 是该文两枚单侧投影泛函的密度。每个因子有全部固定矩。以上各式的所有余量均在 (1) 所列范数内成立。特别在第三式，联合全变差可先按外场选任意两色各偶的镜奇测试。若再有[偶端的严格增益](../separated/even.md)，相同增益也在此处保留。对一般 $0<s\le1$，令 $s=a b^{-n}$，$1/b\le a\le1$，把 $a$ 对应的球内读数视为 $X_{b^{-n}}$ 的子记录，(4) 保持成立，因 $\Gamma_j$ 所定义的泛函在缩放 $a$ 后乘 $a^\Delta$，各余项在降级后由 Jensen 控制。
