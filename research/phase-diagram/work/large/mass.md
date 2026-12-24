# 大分量的多对数窗口

研究推导，待复核。沿用[响应方程](response.md)的记号，特别是 $b=\beta/N,\ L=\log(2N)$，$g$ 为三维最近邻零场偶周期极限的点积二点。置
$$
         U=\mathcal L^{-1},\quad G_0=U(0),\quad G=U/b,\qquad
         \theta=1-G_0/b,\qquad c_b=\sum_j(D_j^*)^2.
$$
这里 $D^*$ 由[对角测试](../../../ising-to-o-n/work/phase-diagram/diagonal.md)定义，$\widehat{D^*}=2\widehat G/(\widehat G*\widehat G)$。$c_b$ 在所考察参数上统一有界。

## 结论

设 $\beta\in\mathcal D_N,\ \beta\le NG_0$，则
$$
 \boxed{\quad
    0\le NG_0-\beta+\tfrac12\beta m_*^2\le C L^{30},\qquad
    |\delta-2+D^*_0-\theta c_b|\le C L^{30}/N .
 \quad}                                                              \tag{1}
$$
特别是应用到 $\beta_*$ 和任一有序集边界，可将[原来的 $O(N^{1/4}\log N)$ 候选窗口](../../../ising-to-o-n/work/phase-diagram/mass.md)缩为小于任意正幂。这里没有判定此窗口内有序和无序出现的次序。下文只需考虑 $N$ 充分大，余下有限范围用原窗口放大常数。

## 红外亏量在短距离的常数部分

由[原窗口](../../../ising-to-o-n/work/phase-diagram/mass.md#一结论)，$0\le\delta\le2$，$|\beta\mathcal Lg(x)|\le 2g(x)$ 对 $x\ne0$ 成立，且
$$
   \|g-G\|_\infty\le \varepsilon=C L N^{-3/4}.
$$
这里需把最后一个粗界拆成一个截距和一个变化量。对任意固定 $C_0$，
$$
     |g(x)-G(x)-\theta|\le C\langle x\rangle/N
                                      \quad(|x|_\infty\le C_0\sqrt N). \tag{2}
$$
确实红外界给出
$$
    \widehat g=m_*^2\delta_0+\widehat G-\Delta,\qquad \Delta\ge0
$$
（密度按对偶环面概率 Haar 测度），所以左侧正是 $\int(1-\cos(p\cdot x))\Delta(p)\,dp$。$\lambda(p)$ 记为 $\mathcal L$ 的符号。$\lambda\Delta$ 的傅里叶系数是 $\mathcal L(G-g)$，在 $x=0$ 处为 $\delta/\beta$，故处处绝对值至多 $C(\langle x\rangle^{-1}+\varepsilon)/N$。对 $1\le t\le C_1\sqrt N$，用半径 $2/t$ 支撑、半径 $1/t$ 内等于一的光滑非负截断，有
$$
    \int_{|p|\le1/t}\lambda(p)\Delta(p)\,dp
       \le\frac{C}{N}\sum_x t^{-3}(1+|x|/t)^{-5}
                              (\langle x\rangle^{-1}+\varepsilon)
       \le \frac{C}{Nt}.
$$
全域积分也至多 $C/N$。取 $t=\langle x\rangle$，球内用 $1-\cos(p\cdot x)\le C t^2\lambda(p)$，球外分半径 $1/s$ 的二进环带，每带至多 $Cs/N$，即得 (2)。

## 对角读数与远点的关系

取 $m=g(a)\ge N^{-20}$，$a\ne0$，$H=\min(\sqrt N,|a|_\infty)$。证明
$$
 \left|\frac{\beta\mathcal Lg(a)}{g(a)}
           -(2-\delta-D^*_0+\theta c_b)\right|\le C L^{30}/H^2.       \tag{3}
$$
$H<L^{10}$ 时取粗界。其余情形用[响应方程 (1)–(2)](response.md#结论)，$r=\lfloor H/L^3\rfloor$。对 $|z|_\infty\le r$ 以 $T^z$ 求和，由[同页 (4)–(5)](response.md#对角测试的权)得
$$
  |D_z-D_z^*|
     \le C\left[
         (1+L^{20})/r^2
        +\frac{1}{H\langle z\rangle}
        +\varepsilon L^{21}\phi_z
        +L^{23}/N
        \right]
     \le C L^{27}\left(H^{-2}+\frac1{H\langle z\rangle}\right).        \tag{4}
$$
其中 $T^z$ 第零行与 $w_q-1$ 的配对用[远点相对变化](../../../ising-to-o-n/work/phase-diagram/mass.md#二远端附近的相对变化)和
$\sum_q|T^z_{0q}|\langle q\rangle\le C/\langle z\rangle$。后式按 $s=\max(\langle z\rangle,\langle q-z\rangle)$ 分二进环带，每带至多 $C/s$。换 $g$ 为 $G$ 的费用为 $\varepsilon L^{21}(K*\phi^2)_z$ 乘常数。注意 $3r+2\le cH$ 可由增大 $N$ 保证。

现在只取 $T=T^0$，把 (4) 中的两项重新估计。第一，源项所在的第零行为偶函数。由[对称二阶差分 (15)](bootstrap.md#未扰动图上的原点)及 $\sum_q |T_{0q}|\langle q\rangle^2\le C L$，有
$$
             \left|\sum_q T_{0q}(w_q-1)\right|\le C L^2/H^2 .
$$
第二，由 (2)，
$$
 \left|\sum_{p,q} T_{pq}D_p(g(p-q)-G(p-q))
              -\theta\sum_{p,q} T_{pq}D_p\right|\le C L^{22}/N .
$$
确实在 $s=\max(\langle p\rangle,\langle q\rangle)$ 的二进环带，$|T_{pq}|\langle p-q\rangle\le C s^{-4}$，且 $\sum_{|p|_\infty\le s}|D_p|\le C L^{21}s$，故每带至多花费 $C L^{21}/N$。

由[对角测试 (1)](../../../ising-to-o-n/work/phase-diagram/diagonal.md#一结论)平移得 $\sum_q T_{pq}=D^*_p+O(r^{-2})$。故
$$
 \left|\sum_{p,q}T_{pq}D_p-c_b\right|
   \le C\left[
           \frac{L^{21}}r+\sum_{|p|_\infty\le r}
              \frac{|D_p-D^*_p|}{\langle p\rangle^2}+\frac1r
          \right]\le C L^{28}/H .
$$
这里中项用 (4)，末项用 $D^*$ 的平方尾。因 $|\theta|\le C/H$，把这两处改进代回测试即得
$$
              |D_0-D_0^*+\theta c_b|\le C L^{30}/H^2 .
$$
结合[原点恒等式 (4)](../../../ising-to-o-n/work/phase-diagram/leg.md#二允许插入长边的局部方程)得到 (3)。

## 用不可和性确定常数项

令 $\kappa=2-\delta-D^*_0+\theta c_b$。按[原窗口第四节](../../../ising-to-o-n/work/phase-diagram/mass.md#四消去远距离的常数项)，$X_R=\sum_{Q_R}g\ge cR$，且在 $N^2\le R\le N^6/2$ 有一个尺度满足 $X_{2R}\le64 X_R$。以 $Q_R$ 上为一，$Q_{2R}$ 外为零的光滑非负截断 $f$ 求和，并使 $|\mathcal Lf|\le C/R^2$ 且支撑仍在 $Q_{2R}$。有
$$
    |\kappa|X_R
      \le C\left[(N/R^2+L^{30}/N)X_{2R}+N+R^3 N^{-20}\right].
$$
首项来自分部和 (3)。$Q_{\sqrt N}$ 内由 $g(x)\le C/\langle x\rangle$ 及原点的 $\beta\mathcal Lg(0)=N-\delta$ 共支付 $O(N)$。二点小于 $N^{-20}$ 的位置无须作除法，直接用 $|\beta\mathcal L g|\le2g$。因此 $|\kappa|\le C L^{30}/N$。

置 $\mu=C_1 L^{30}/N$，$C_1$ 足够大，则全格上有
$$
 (\beta\mathcal L+\mu)g\ \ge\
       (N-2)\mathbf1_0-C L^{30}\mathbf1_{\{0<|x|_\infty\le\sqrt N\}}
                    \langle x\rangle^{-2}g(x)-C N^{-20}.
$$
以 $t=2\mu/\beta$ 作用 $(\mathcal L+t)^{-1}$，取原点。该核逐点至多 $C/\langle x\rangle$，所以中项至多花费 $C L^{30}\sum_x\langle x\rangle^{-4}\le C'L^{30}$，末项花费 $C N^{-20}/t$。利用零动量原子与 $G_0-\int(\lambda+t)^{-1}\le C\sqrt t$ 得
$$
          \beta\ge NG_0-CN\sqrt t-C'L^{30}+\tfrac12\beta m_*^2 .
$$
由 $N\sqrt t\le C L^{15}$，这就证明 (1)。

## 热响应的正区

对 $g(a)\ge N^{-20},\ H\ge L^{31}$，[正访问核](../../../ising-to-o-n/work/phase-diagram/renewal.md#二严格正的访问核)与 (4) 给出
$$
  \frac\beta{2g(a)}\sum_{l\sim z}\operatorname{Cov}(C_{0a},C_{zl})
            =\tfrac12(D_z-\mathbf1_{z=0})\ge c\langle z\rangle^{-2}
             \quad\left(|z|_\infty\le H/L^{30}\right).
$$
另一个端点同理。需要远端二点下界的是[三标签平均](average.md)的误差。即使有此正区，两个端点邻域以外的响应之和仍未受控。
