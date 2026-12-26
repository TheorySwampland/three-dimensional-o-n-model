# 放开镜面后的高响应点不能沿触面迹连续出现

**研究推导，待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$，不假设全格距极限。沿用[两种镜面方向](seam.md)的 $\alpha,\eta$、折叠真空及 $r_x$。对坐标或面对角整格镜面，记 $\bar x$ 为反射像，$n$ 为带号法向量，非零坐标均为 $\pm1$。记 $g(R)$ 为自由全格复二点的轴值，$R\ge1$。以下各期望界均先固定位置和全部半径，再沿对称自由穷竭取上极限。

## 短块上的平方

取充分小的任意固定 $\lambda\in(0,1/10)$，$L=\lfloor R^\lambda\rfloor$，$D=x_0+Q_L$，$n\cdot x_0=R$。有 $\epsilon>0$，使
$$
 \boxed{\quad
     \limsup_{\rm box}\frac1{|D|}
          \sum_{x\in D}\mathbb E[(1+m_x)r_x^2]
                           \le C R^{-\epsilon} g(\lfloor R/4\rfloor)
      \quad}                                                          \tag{1}
$$
其中 $2m_x$ 为折叠底图入射度。这是对放开定向的**条件概率平方**估计。右边的 $g$ 可换为 $G(x_0,\bar x_0)$，见下文。

记 $g_*=g(\lfloor R/4\rfloor)$。对 $x\in x_0+Q_{4L}$，由[改动一张方向表](seam.md#从边到点)及[固定荷重数矩](../../switch/visit/mark.md#余荷固定时的边占用矩)，
$$
        \mathbb E r_x=G_{\rm box}(x,\bar x),\qquad
                  \mathbb E[(1+m_x)^j r_x]\lesssim_j g_* .
                                                                         \tag{2}
$$
事实上按 $r_x$ 倾斜就是原图的 $x-\bar x$ 单源，折叠处度数由两个物理点的度数控制。

## 大环带中不再有另一个高点

取 $\ell=\lfloor L^{1/4}\rfloor$，$t\in(0,1)$。称 $x$ 为高点若 $r_x\ge t$；在高点中，若存在 $y$ 满足 $\ell\le |y-x|_\infty\le 2L$ 且 $r_y\ge t$，称 $x$ 为坏点。则
$$
       \limsup_{\rm box}\mathbb E[r_x\mathbf1_{\{x\text{ 坏}\}}]
                   \lesssim t^{-2} g_* [\,L^3 g_*+\ell^{-c}\,]
                         \qquad(x\in D).                               \tag{3}
$$
确实由[两个定向比 (1)–(2)](balance.md#点态不等式)，给定重数后
$$
          r_x r_y\le a(x+y)+
              \Pr_\eta(E_\ell^c\mid\text{重数}),
$$
其中 $a(x+y)$ 是只将 $\alpha$ 的净出量改为 $2x+2y$ 的计数比，$E_\ell$ 是过 $x$ 的全部 $\eta$ 闭迹留在 $x+Q_{\ell-1}$。第二项对所有候选 $y$ 是同一个数。若其至少为 $t^2/2$，在 $r_x$ 倾斜下用[过根闭迹 (1)](collar.md#镜像源倾斜下过根的平衡方向闭迹有一致半径幂尾)及 Markov，费用至多 $C t^{-2}g_*\ell^{-c}$。若有一项 $a(x+y)\ge t^2/2$，因 $r_x\le1$，上界可直接回到折叠真空。令 $C$ 表物理荷矩，则
$$
               \mathbb E a(x+y)
                    \le C_{\rm box}(x+y-\bar x-\bar y)
                    \lesssim g_*^2
$$
由变回原图和普通 Wick。写不等号也允许分母为零的重数不计。按 $O(L^3)$ 种位置求和得 (3)。

## 在开迹上分组

只计既高又不坏的点。给定重数，按 $\alpha$ 取均匀定向，在镜面之外均匀配对，以 $I_x$ 表至少一条触面迹经过 $x$。由[在该点暂不配对的计算](seam.md#从边到点)，
$$
            r_x\le \Pr_\alpha(I_x\mid\text{重数})\le2r_x .
$$
对每条触面迹固定方向，按顺序读出。若在 $D$ 内遇到既高又不坏的位置 $x$，从此处起沿迹标出 $L$ 次通过，期间不再起新组。这 $L$ 次均在 $x_0+Q_{2L}$，且在镜面终端以前。凡在这一组中被计到的既高又不坏的位置都在 $x+Q_{\ell-1}$，故不同位置数至多 $C\ell^3$。同一位置被多组或多条迹覆盖时用并界即可。因此逐样本有
$$
      \sum_{x\in D}\mathbf1_{\{x\text{ 高且不坏}\}}\mathbf1_{I_x}
            \le \frac{C\ell^3}{L}
                \sum_{x\in x_0+Q_{2L}}m_x\mathbf1_{I_x}.
$$
先平均方向与配对，后由 (2) 积分，归一到 $|D|$ 至多 $C g_* L^{-1/4}$。不是高点时 $r_x^2\le t r_x$。坏点用 (3)。于是
$$
       \frac1{|D|}\sum_{x\in D}\mathbb E r_x^2
           \lesssim g_* [\,t+t^{-2}(L^3 g_*+\ell^{-c})+L^{-1/4}\,]
$$
按约定取上极限。因 $g_*\lesssim1/R$，取 $t=R^{-\delta}$，$\delta>0$ 足够小，即有严格负幂。用 (2) 的二次矩和 Cauchy 加上 $1+m_x$，只须把该幂减半。

上述每次使用 $g_*$ 都只为控制 $|x-x_0|,|y-x_0|\le4L$ 时 $G(x,\bar y)$ 的上界。由[方向相对梯度 (1)](../../large-charge/relativegradient.md)及轴值的多项式下界，该核在这些位移下至多为 $C G(x_0,\bar x_0)$。具体可逐步使用 $O(\log^C R/R)$ 的相对误差，$L\le R^{1/10}$。因此 (1) 有所称的另一版本。
