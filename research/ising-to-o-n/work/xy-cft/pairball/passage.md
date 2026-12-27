# 由相对迹的峰到两端固定场间的有限维曲线

**研究推导，待复核。** 三维临界自由 XY。在[微小异宿 (6)](../secant/rise.md#任意小的严格上升)取非静止 $R_j$ 的整轨
$$
      P_j(t)=S_tR_j,\qquad \sup_{t\in\mathbb R}d_{\rm law}(P_j(t),P)\to0,
           \qquad P_{j,\pm}=\lim_{t\to\pm\infty}P_j(t)\in F .
$$
这里 $P\in F$，取单位距磁二点归一。只使用这些整轨，不要求任意两枚附近的固定场有同轨连接。

## 有限维速度和观测

令 $E$ 为 $P$ 上内部、空间正交不变的实维三标量初级态空间，有限维。取[归一磁响应 P40](../pulse/direction.md)的线性映射 $z\mapsto\mathcal V_z$，在分离点表或固定光滑紧支磁窗矩上读。令 $E_0=E\ominus\ker\mathcal V$。以 $r=\dim E_0$ 份固定磁读数 $F_i$ 使
$$
      \mathfrak T z=(\mathcal V_z(F_i))_{i=1}^r,\qquad
        \mathfrak T:E_0\longrightarrow\mathbb R^r
$$
为同构，允许 $r=0$。在所有磁聚点 $Q$ 上取
$$
          X(Q)=\mathfrak T^{-1}\big(F_i(Q)-F_i(P)\big)_{i=1}^r,
        \qquad B_j(t)=\partial_t X(P_j(t)).
$$
另写 $a_j(t)=\sqrt{A(P_j(t))}$ 及
$$
                  c_j(t)=\sup_s e^{-\nu|s-t|}a_j(s)>0
$$
如[整轨首阶](orbitcost.md#微小异宿上的首阶)。$\nu>0$ 对 $P$ 充分小。称 $c_j(t)=a_j(t)$ 的时刻为峰。每份轨道都有峰，因为任意 $t$ 的上确界在某个 $p$ 达到，且
$$
      c_j(p)=a_j(p),\qquad
               c_j(s)=e^{-\nu|s-p|}c_j(p)
                                   \quad(s\text{ 在 }p,t\text{ 之间}). \tag{1}
$$
由指数三角不等式即得。

对任意固定上述磁读数 $G$ 及固定 $L>0$，一致有
$$
 \begin{split}
     |B_j(t)|&\le C c_j(t),\\
     \partial_t G(P_j(t))&=\mathcal V_{B_j(t)}(G)+o_G(c_j(t)),\\
     \sup_{|s|\le L}|B_j(t+s)-B_j(t)|&=o_L(c_j(t)).
 \end{split}                                                       \tag{2}
$$
第一行由[P39](../pulse/response.md)。后两行由反证，若有例外 $t_j$，以 $P_j(t_j)$ 为中心取 $c_n=c_j(t_j)$ 用[固定时段 P40](../pulse/direction.md#整个固定时段的归一磁响应)。任意固定时段内除以 $c_n$ 的全部导数收敛到同一 $\mathcal V_z$，故 $B_j(t_j+s)/c_j(t_j)$ 收敛到同一 $\operatorname{pr}_{E_0}z$。这也说明为什么只保留 $E_0$ 即够。

$G$ 还可取[质量坐标](orbitcost.md) $w=d_2$ 或 $u=d$，此时约定
$$
            \mathcal V_z(w)=\mathcal V_z(u)=-4\pi\lambda_z
$$
并用[二点漂移 (1)](drift.md#结论)。$\lambda_z$ 在 $\ker\mathcal V$ 上为零，已由分离二点本身检测。故这些附加坐标无需增大 $E_0$。

## 所有峰都被检测时

记 $\mathcal B\subset E_0$ 为沿任意子列和任意峰 $p_j$ 的 $B_j(p_j)/c_j(p_j)$ 全部极限，非空紧。先有不涉及秩的两条结论。

* 若 $0\notin\mathcal B$，则
  $$
                  \inf_{t\in\mathbb R}|B_j(t)|/c_j(t)\ge\kappa>0    \tag{3}
  $$
  对大 $j$ 成立，并且 (1) 所用 $p$ 与 $t$ 的距离有统一上界。
* 若有一个实线性泛函 $\ell$ 在 $\mathcal B$ 上处处不为零，则
  $$
                |\ell(B_j(t))|\ge\kappa c_j(t)                     \tag{4}
  $$
  对大 $j$ 的整条轨道成立。每条轨道上符号恒定，允许各轨道的符号不同。

证明先用 $0\notin\mathcal B$。若 (1) 中存在 $|p-t|\to\infty$，令方向固定为 $\sigma=\pm1$，取 $B_j(p)/c_j(p)\to b\ne0$。对任一固定 $L>0$，由 (1)、(2) 有
$$
              |b|=\lim_j|B_j(p+\sigma L)|/c_j(p)
                          \le C e^{-\nu L},
$$
矛盾。故距离统一有界。此时 (2) 又给
$B_j(t)=B_j(p)+o(c_j(p))$，$\mathcal B$ 的紧性给 (3) 及相同论证下的 (4)。符号用连续性。这里没有将峰处极限 $z$ 的平方范数判作一，也没有预先假设离峰位置可检测。

这给一个二分。若 $r\le1$，则或存在峰子列其全部归一磁速度趋零，或有 (4)。一般秩下，只需一个固定磁矩、有限线性组合或 $w$ 在**所有峰极限**上响应不为零，即可用 (4)。若只有 (3)，下节结论仍可在统一开半锥中的子段上使用。

## 两端都保留的曲线

假定 (4) 的峰条件，取子列固定正负号 $\sigma$。令 $x=\ell\circ X$，
$$
         l_j=\sigma\big(x(P_{j,+})-x(P_{j,-})\big)>0 .
$$
则
$$
 \boxed{\quad
    l_j\longrightarrow0,\qquad
      \int_{\mathbb R} c_j(t)\,dt\asymp l_j,\qquad
                    \sup_t c_j(t)=o(l_j).
       \quad}                                                      \tag{5}
$$
前两项由连续性和 (2)、(4) 积分。对任一固定 $L$，在 $c_j$ 最大处 $p$ 起取长 $L$ 的时间段，(2)、(4) 使 $l_j\ge L(\kappa-o_L(1))c_j(p)$。最大值存在，因两端是固定场，$c_j$ 在无穷远趋零。送 $L\to\infty$ 得末项。

以
$$
    \tau=\sigma\frac{x(P_j(t))-x(P_{j,-})}{l_j}\in[0,1]
$$
参数化紧化后的整轴，逆函数写 $t=t_j(\tau)$。存在子列和 Lipschitz 曲线 $Z:[0,1]\to E_0$，有
$$
 \boxed{\begin{gathered}
               Z(0)=0,\qquad \sigma\ell(Z(\tau))=\tau,\\
     \frac{G(P_j(t_j(\tau)))-G(P_{j,-})}{l_j}
                \longrightarrow \mathcal V_{Z(\tau)}(G)
                      \quad\text{在 }[0,1]\text{ 一致}.
 \end{gathered}}                                                    \tag{6}
$$
同一子列用于任意固定 $G$。确实 $Z_j(\tau)=(X(P_j(t_j(\tau)))-X(P_{j,-}))/l_j$ 由 (2)、(4) 一致 Lipschitz，先取一致极限。由 (2) 第二行在任一子段积分，误差至多 $o_G(1)$ 乘该段参数长度，用 (4) 即可。特别在 $\tau=1$ 得两枚固定场的非零割线。若 $r=1$，$Z(\tau)=\tau Z(1)$。对一般 $r$ 还有
$$
        Z'(\tau)\in\overline{\operatorname{conv}}
             \{b/(\sigma\ell(b)):b\in\mathcal B,\ \sigma\ell(b)>0\}
                                  \quad\text{几乎处处}.
$$
因为每一点的 $Z_j'$ 由 (1) 的邻峰和 (2) 给一致趋近该集合的读数，任一弦的斜率是导数的平均。这里 $\mathcal B$ 可换为定号子列自己的峰极限集。

若每个峰极限 $\lambda_z\ne0$，可直接以 $x=w$ 代替 $\ell\circ X$，(2) 及其后的论证逐项相同，此时 $l_j=|\Delta(P_{j,+})-\Delta(P_{j,-})|$。由[整轨正余量 (3)–(5)](orbitcost.md#微小异宿上的首阶)，还得到
$$
 \begin{gathered}
        c_*\int_{\mathbb R} c_j(t)^2dt
                 \le \int_{\mathbb R}D_j(t)dt=o(l_j),\\
         \int_{\mathbb R}e(P_j(t))dt
               =\tfrac32\big(\Delta(P_{j,+})-\Delta(P_{j,-})\big)
                                      +3\int_{\mathbb R}D_j(t)dt .
 \end{gathered}
$$
第一行下界也可直接由 $e/3=w'/2+o(c_j)$ 及 (4) 得到。

## 尚需排除的情形

(6) 的两端是每条异宿的实际端点，极限曲线只在**差商**上取得，没有补出一条固定场曲线。端点处的维三根可能分裂，[实际可微曲线的 Schur 论证](../isolation/schur.md#对一条实际曲线的约束)不能原样套用。若有该处所用的共同谱隙和[两场相对误差 (3)](../isolation/fixed.md#一个两端相对误差条件)的对应版本，还须使两端同用的消元精度足以读取维三对数项。另一方面，若有峰的 $\mathcal V_z=0$，上面的峰方法不能确认整轨长度。此时[伸缩与特殊共形联合检测](../pulse/moment.md#联合检测的范围)能区分 $z\ne0$ 和不可见情形，但后者是否能在实际峰上存在仍未判定。
