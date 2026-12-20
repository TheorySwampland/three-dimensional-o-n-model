# 只改动观察点的六条边

取三维最近邻单位球面模型，$3\le N<\infty$，外场 $h X$ 沿第一轴。沿用[正场压强](field.md)的 $M=M_\beta(h), P=P_\beta(h)$ 和[长键响应](response.md)的 $D(1)$。$g_\beta(1)$ 是零场周期态的最近邻点积。定义
$$
 q(h)=1-\nu_{\beta,h}(X_0^2),\quad q_0=(N-1)/N,\qquad
 c_\beta=\frac1N\sum_x\pi_\beta(s_0\cdot s_x)
$$
允许 $c_\beta=\infty$。取
$$
 A_0=\sum_{j\sim0}s_0\cdot s_j,\qquad
 R_\beta(h)=\left.\frac d{dt}\log
       \frac{\nu_{\beta,h}(X_0 e^{\beta(e^t-1)A_0})}
            {\nu_{\beta,h}(e^{\beta(e^t-1)A_0})}\right|_{t=0}.
$$
改变的只是原点的六条最近邻边，观察点自身的场强也保持不变。下文给出一个局部相对响应判据，尚待复核。

## 单点恒等式

对 $h>0$ 有
$$
 \begin{aligned}
 R_\beta(h)
   &=6\beta(1-g_\beta(1)-D(1))-(N-1)+\frac{h q(h)}{M},\\
 R_\beta(0+)
   &=6\beta(1-g_\beta(1))-(N-1)+q_0/c_\beta .                        \tag{1}
 \end{aligned}
$$
第一式只用单位球面第一坐标的切向梯度 $e_X-X_0s_0$。它的散度是 $-(N-1)X_0$，对 Gibbs 权在原点分部积分给
$$
 (N-1)M=\beta\left[6M-\nu_{\beta,h}(X_0 A_0)\right]+h q(h).
$$
代入 $R_\beta(h)=\beta[\nu_{\beta,h}(X_0 A_0)/M-\nu_{\beta,h}(A_0)]$ 即得。以下只在 $m_*=0$ 下使用第二式。这时正场趋于零场平移不变态，$q(h)\to q_0$，而
$$
          M/h\longrightarrow c_\beta,\qquad
          P\le c_\beta h^2/2.                                      \tag{2}
$$
下极限由[横向 Ward 和](../embedding/uniform.md#横向二点的二阶空间矩)保留固定有限子集。若 $c_\beta$ 有限，[切面判据](../continuity/cut.md#切面)给周期磁化率收敛。因 $M/h$ 在有限图不增，在正场可取周期极限，故 $M/h\le c_\beta$，再积分便有压强上界。

在紧逆温区间的 $0<h\le1$ 还有
$$
 \begin{aligned}
 M\partial_h R_\beta(h)
   &= q(h)\left(1-\frac{h\partial_h M}{M}\right)
         + h\partial_h q(h) - 2\beta M\partial_\beta M ,\\
 |h\partial_h q(h)|&\le C M.                                      \tag{3}
 \end{aligned}
$$
第一式用 $\partial_\beta P=3D(1)$，或直接在有限图对两个参数求导再取极限。第二式用[局部多项式比较](../os/vector/energy.md#仿射单点权)，三分量用[二态矩阵比较](../os/vector/qubit.md)，有 $|\operatorname{Cov}(X_0^2,X_j)|\le C K(0,j)$，其中 $K$ 是横向二点。也可只用原点正仿射因子 $1\pm X_0/2$ 两次，按[纵向协方差支配](../ising-ii/lorentz.md)和 $Y$ 符号条件非负性将加权后的纵向协方差绝对值控制在 $C K(0,j)$。求和用 Ward 行和。正场指数尾使这些微分都能传到极限，见[正场微分](chain.md#正场微分)。

## 阈值若分开

令 $0<a<\beta_*<b<\beta_{\rm ord}$。则对任意 $\eta>0$ 及 $p>1$，有两列参数 $(\beta,h)$，其中 $\beta\in(a,b)$，$h\downarrow0$，$M\to0$，$M/\sqrt h\to\infty$。第一列满足
$$
 \boxed{\quad
 0<\partial_\beta\log P=o(\log^p(e/M)),\qquad
 \liminf\frac{M}{h}[R_\beta(h)-R_\beta(0+)]
                     \ge q_0(1/4-\eta).
 \quad}                                                            \tag{4}
$$
第二列满足
$$
 \boxed{\quad
 0<\partial_\beta\log M=o(\log^p(e/M)),\qquad
 \liminf M\partial_h R_\beta(h)\ge q_0(1/2-\eta).
 \quad}                                                            \tag{5}
$$
两列均可要求正的相应绝对导数 $\partial_\beta(P/h)$ 或 $\partial_\beta M$ 趋于零。特别地，若对无序内区只能证明 $M\partial_h R_\beta\le c<q_0/2$，且仅在热响应正而趋零、$M/\sqrt h\to\infty$ 的参数上证明，也足以排除阈值分开。还可将条件改成 (4) 的割线上界，常数取严格小于 $q_0/4$。

### 自适应的温度选择

取 $A$ 为 $P/h$ 或 $M$。二者均在正场递增或不减，且 $M/2\le A\le M$。令
$$
 \Psi(x)=\log^{1-p}(e/x),\qquad
 U=\sup_{a\le t\le b} M_t(u)\longrightarrow0
                             \quad(u\downarrow0).
$$
最后一步由零场分类和紧性得出，否则取逆温聚点会有正磁化的平移不变零场态。给定正整数 $k>1$，在 $u^k\le h\le u$ 固定同一条罚函数
$$
 r(t)=2\Psi(U)\left(\frac{(t-\beta_*)_+}{b-\beta_*}\right)^2
              +u^{2k}\frac{t-a}{b-a}.
$$
取
$$
 f(h)=\max_{a\le t\le b}\{\Psi(A_t(h))-r(t)\},\qquad
 L(h)=\Psi^{-1}(f(h)).
$$
当 $u$ 充分小时，$f>0$ 且所有最大点都在开区间内部。确实 $A_{\beta_*}(h)/\sqrt h\to\infty$ 由[盒压强下界](field.md#不可和时的积分下界)得到，而 $A_a(h)\le C h$，故两者的 $\Psi$ 值之差至少为 $c_p\log^{1-p}(e/h)$，大于 $\beta_*$ 处的罚值。右端目标值为负。由于 $\Psi'$ 在 $(0,1]$ 有正下界，
$$
             L(h)\ge A_{\beta_*}(h)-C_p u^{2k}.
$$
对任意最大点 $\beta$ 有 $L(h)\le A_\beta(h)$。温度的驻点条件给出
$$
 0<\partial_\beta\log A_\beta(h)=
                \frac{r'(\beta)}{p-1}\log^p(e/A_\beta(h))
                          =o(\log^p(e/M)).
$$
这是按磁化自身控制损失，允许 $M$ 趋于零任意慢。

在当前闭场区间上 $L$ 不减且 Lipschitz。在可微点，任一最大项的场导数都等于最大值的场导数，故
$$
 \frac{h L'}L=
 \frac{h\partial_h A_\beta}{A_\beta}
      \left(\frac{\log(e/L)}{\log(e/A_\beta)}\right)^p
 \ge \frac{h\partial_h A_\beta}{A_\beta}.
$$
由 $\log(L(u)/L(u^k))\le (k/2)\log(1/u)+O(1)$，可先取 $k$ 充分大，再于每个充分小的 $u$ 选场和最大点满足
$$
            h\partial_h A_\beta/A_\beta\le1/2+\eta .
$$
所有选点都有 $M/\sqrt h\to\infty$。由于 $M\log^p(e/M)\to0$，绝对温度导数的断言也随之成立。

### 两个后果

对 $A=P/h$，选点满足 $hM/P\le3/2+\eta$。用 (1) 得
$$
 \frac M h [R_\beta(h)-R_\beta(0+)]
     =q(h)-q_0\frac{M}{h c_\beta}
                        -2\beta M\partial_\beta (P/h).
$$
若 $c_\beta$ 有限，$M/(h c_\beta)\le hM/(2P)$ 由 (2) 给出。无限时该比值为零。配合 $q(h)\to q_0$ 得 (4)。

对 $A=M$，直接把选点代入 (3) 即得 (5)。两个推导都没有把固定单点增强时响应的符号，替换成响应随均匀场强的变化符号。需要控制的是后一种变化，尚未证明所需的上界。
