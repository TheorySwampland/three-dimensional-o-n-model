# 有限横截面的零荷基态与带荷隙

**条件定理，研究推导待复核。** 采用[静态谱底](static.md#两种次序)的连续 GG 点词律。起点 $t$ 的任一端，实空间表 $u$ 有界紧支，$\ell>0$ 为物理时间。取 $H_b=H_b(0)$ 和原真空 $\Omega$，记
$$
        K_b(u,\ell)=e^{-\ell H_b(u)},\qquad
           \lambda=e^{-\ell E_0(u)} .
$$
以下的中性近底只在 $\mathcal R$ 中读取。它是 $\Omega$ 在全部有界紧支实空间表和全部正时间的 $K_0$ 下生成的闭线性空间。这些自伴算子均约化于该空间。由[静态真空矩 (3)](static.md#谱底的正读法)，$H_0(u)$ 限制在 $\mathcal R$ 中仍以 $E_0(u)$ 为谱底。

## 一条必要条件

定义
$$
  d_\ell(u)=\lim_{\delta\downarrow0}\,
       \inf_{\substack{\psi\in\mathcal R,\ \|\psi\|=1\\
          \mathbf1_{[E_0(u),E_0(u)+\delta]}(H_0(u))\psi=\psi}}
                           (\psi,e^{-\ell H_0}\psi).
$$
若 $M_{b,t}(u)=0$，则
$$
                  \boxed{\quad d_\ell(u)\le e^{-\ell m_b(t)}
                                         \quad(\ell>0).\quad}       \tag{1}
$$
若 $H_0(u)|_{\mathcal R}$ 的底是**孤立单重**本征值，则
$$
                m_b(t)>0\ \Longrightarrow\ M_{b,t}(u)>0.          \tag{2}
$$
这里只需中性算子，带荷的原谱或改后谱均无需孤立。若同时 $h_*(t)>0$，则由[有限面积的大荷极限](reservoir.md#大荷和横截面的次序)，
$$
                    \inf_{b\ge1} M_{b,t}(u)/b>0.
$$
这不把有限横截面上的正数当成随截面扩大的一致下界。

## 在热场板上减去一张原传播

置 $r>0$，
$$
       L_b(r)=K_b(u,\ell)-r K_b(0,\ell)+r^2 K_b(-u,\ell).
$$
则
$$
                \|L_b(r)\|\le\|L_0(r)|_{\mathcal R}\| .           \tag{3}
$$
注意中间带负号，不能逐项取模。用[静态热窗](static.md#两种次序)的 $X=X_t(u,\ell)$，一张板上的权为
$$
              F_r(X)=e^X-r+r^2 e^{-X}>0,\qquad
                   |(\log F_r)'(X)|\le 2 .
$$
确实 $e^X+r^2e^{-X}\ge2r$，上述导数的分子至多为这一和。所有时间复制均用同一实权。

设 $G$ 为 $k$ 张相邻板上这些正权的乘积。固定任一纯点端词 $v$，或再乘有限组热、磁通相位。取任意 $k\ge1$，先在共同有限格上作真积分。墙面上的热测试可留一格余量。由于各板内有界质量改变的支撑互不重叠，
$$
         G\,\exp\!\left(\tfrac12(s-t)\epsilon^2\sum_x\rho_x^2\right)
$$
逐站随半径不减，只需取 $s>t+2\|u\|_\infty$，$s$ 与 $k,r$ 无关。中心化只给 $X$ 加常数，不影响导数界。在固定模长下，[条件角配分比](dose.md#热场的随机序)随每份半径不增，齐次 $s$ 径向律满足 FKG。因而用 $G$ 改权再除同样改权的真空，端表值至多为 $s$ 处同一点表的齐次值。相位先取模，点乘子不随半径改变。

对每个固定 $k$ 先取周期及格距极限，再看 $k$ 增长。热板的乘积用有限个实指数的和传入，漏掉的薄层由[热场二阶连续性](../guard/thermal.md#结论)补回。齐次 $s$ 下的反射表始终分离，由[任意位置的点表上界](../bound/chess.md#结论)得到
$$
           |(v,L_b(r)^k v)|\le C_v(\Omega,L_0(r)^k\Omega).
$$
这里 $C_v$ 不依赖 $k$。对偶数 $k$ 取根后送 $k\to\infty$，有相位的点词张成稠密，得到 (3)。没有要求 $L_b(r)$ 是正半定算子。

## 定量下界

置
$$
 \begin{aligned}
  d_{\ell,\delta}&=\text{定义 }d_\ell\text{ 时固定 }\delta
                               \text{ 的下确界},\\
  g_\delta&=\lambda(1-e^{-\ell\delta}),\qquad
  C_\ell=\|K_0(-u,\ell)\| .
 \end{aligned}
$$
左端带荷板取近底向量，有
$$
        \|L_b(r)\|\ge
              \lambda e^{-\ell M_{b,t}(u)}-r e^{-\ell m_b(t)} .
$$
右端在 $\mathcal R$ 中将单位向量按上述能带及其补分解，设补向量范数为 $z$。第一项至多 $\lambda-g_\delta z^2$。第二项至多 $-r d_{\ell,\delta}(1-z^2)+2r z$，末项至多 $C_\ell r^2$。负谱模至多 $r$。故 $0<r<g_\delta/2$ 时，
$$
 \boxed{\quad
 \lambda(1-e^{-\ell M_{b,t}(u)})
         \ge r(d_{\ell,\delta}-e^{-\ell m_b(t)})
                              -(C_\ell+2/g_\delta)r^2.
 \quad}                                                             \tag{4}
$$
若左端为零，先除 $r$ 再送零，最后送 $\delta\downarrow0$，得到 (1)。

在孤立单重情形，归一底向量记为 $\psi_u$。它与 $\Omega$ 的内积非零，由[真空矩指数率](static.md#谱底的正读法)和孤立性即知。故 $d_\ell(u)\ge|(\Omega,\psi_u)|^2$。当 $m_b(t)>0$，取 $\ell$ 充分大，$\delta$ 小于孤立隙，(4) 给严格正下界。若原真空有隙，[小静态质量改变](../lattice/potential.md#能量与质量参数)给出一个有此性质的邻域。这里没有将小改动结论扩为任意紧支质量表的孤立性。

进一步，固定 $m_b(t)>0$，若有一列 $u_n$ 使 $M_{b,t}(u_n)\to0$，且各 $\ell$ 下 $\lambda_n$ 和 $C_{\ell,n}$ 有共同上下正界，则每个 $\ell,\delta>0$ 都有
$$
            \limsup_n d_{\ell,\delta}(u_n)\le e^{-\ell m_b(t)} .
$$
这是 (4) 先送 $n$ 后送 $r$ 的结果。这些常数界在幅度和支撑面积分别一致有界时自动成立，由真空压强和中心化的 Jensen 即得。因此若还假设共同的孤立单重隙，原真空与改后真空的重叠必趋零。反过来，在一批面积可能增大的截面上，若记 $\ell,\delta$ 也可变，(4) 本身仍能控制可达到的带荷率。此时不能丢掉其中的 $\lambda,C_\ell,g_\delta$。
