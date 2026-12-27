# 微小整轨迹的正半径磁词长度

**研究推导，待复核。** 沿用[每一点都是峰](../pairball/peak.md)的微小整轨 $P_j(t)$，并假定两端极限 $P_{j,\pm}$ 都存在、均为不动场。写
$$
       a_j(t)=\sqrt{A(P_j(t))},\qquad
       h_j=\int_{\mathbb R} a_j(t)\,dt,\qquad
       b_t(r)^2=\langle \Phi^1(0)\Phi^1(re_1)\rangle_{P_j(t)} .
$$
磁场取单位距二点为一，省去 $b$ 的轨号。以下只讨论 $h_j<\infty$；在所有相对极限速度都落在同一严格半空间时，[整段坐标 (5)](../pairball/passage.md#两端都保留的曲线)给 $h_j\to0$。这包括极限点物理空间等于磁空间且恰有一枚实对称维三标量初级态的情形。

## 各个对数间隙只按长度计费

给任意 $p$、$0<r_1<\dots<r_p$，各相邻半径比至少为 $e$，各方向 $n_i$ 和颜色任取。有
$$
     \boxed{\quad
     \int_{\mathbb R}\left|\partial_t
           \left\langle\prod_i
              \frac{\Phi^{a_i}(r_i n_i)}{b_t(r_i)}\right\rangle_{P_j(t)}
                       \right|dt
             \le C^p p^2 h_j\big(1+\log(r_p/r_1)\big).
          \quad}                                                    \tag{1}
$$
允许 $C$ 是充分大固定常数，轨道取充分晚的各行。证明只用[磁点微分的绝对积分 (7)](../pulse/response.md#绝对积分与全部磁碰撞)的局部上界。为避免把参考场单位重复计入，下面写出各半径的费用。

共同比例移位只把整轴平移，故置 $r_p=1$。用 $x_i=r_i n_i$，把未除 $b_t$ 的矩记为 $M$。在每个 $x_i$ 处用半径 $c r_i$ 的[有界磁点代表](../pairsector/germ.md#一枚奇读数投到磁腿)，$c>0$ 充分小。球两两不交，代表模至多 $C b_t(r_i)$。因此 $|M|\le C^p\prod b_t(r_i)$。下文均先除以这份 $b$ 乘积。用[绝对可积响应 (5)](../pairsector/orbit.md#绝对可积的归一响应)求未归一的导数。

* 迹在第 $i$ 腿的 $\rho<c r_i$ 邻域，按[相对接触 (5)](../pulse/response.md#单磁接触的相对误差)，与其参考项相减后，用
  $$
          C^p \rho^{-3} a_j(t+\log\rho)
                              (\rho/r_i)^\kappa
  $$
  上盖。这里在其余各腿仍取适当固定比例的代表。以 $t$ 先积分，$a_j(t+\log\rho)$ 正给 $h_j$，再积 $\rho$ 只付固定常数。参考项自身在对应小球外，距 $x_i$ 为 $\rho$ 时，固定有界区内用 $C^p\rho^{-3}a_j(t+\log\rho)$ 上盖。参考第二点由权函数遮去，由[一阶预测 (3)](../pulse/response.md#从一张镜面到自由预测)即得。
* 固定大球内去掉全部小球，写 $\rho=\min_i |y-x_i|$。各代表再取小一份固定比例，便与迹相距至少 $\rho/2$。用同一阶预测，仍由 $C^p\rho^{-3}a_j(t+\log\rho)$ 上盖。按最近的腿分区并先积 $t$，径向积分从 $c r_i$ 到常数。两类大球内积分合计至多 $C^p p h_j(1+\log(1/r_1))$。
* 大球外用[一枚远迹 (6)](../pulse/response.md#远端的相对误差)，得 $C^p|y|^{-4-\epsilon} a_j(t+\log|y|)$ 上盖。奇数腿可直接略去。参考项同样成立。

所有估计都用了[峰等式 (1)](../pairball/peak.md#迹自身成为包络)。最后对每一 $b_t(r_i)$ 自己的二点导数按上述步骤做一次，两个点距 $r_i$，两腿均取半径 $c r_i$，结果是
$$
        \int |\partial_t \log b_t(r_i)|\,dt
                          \le C h_j(1+\log(1/r_i)).
$$
乘积法则给 (1)。不需要峰导数趋零的任何速度。

## 对不动端点的含义

在两端，(1) 的被测磁词正是[正半径词 (3)](magnet.md#正径向隙是普通磁矩)。两端 $\Delta$ 之差为 $O(h_j)$，只需上一节最后的二点估计取 $r_i=e^{-1}$。故当 $h_j\to0$，满足[同时插值 (1)](interpolate.md#结论与实正半径输入)，甚至把其中 $e^{C_p T}$ 换成 $1+T$。逐带稳定时任意预定有限能带的交织资料之差均为
$$
             O\!\left(h_j \exp\!
              \frac{C\log(1/h_j)}{(\log\log(1/h_j))^{3/2}}\right).
$$
若[有限维磁方向](../pairball/passage.md#有限维速度和观测)的 $h_j^{-1}\int B_j(t)\,dt\to z$，则任一固定点表在两端的磁矩差除以 $h_j$ 趋于 $\mathcal V_z$，由该文 (2) 积分即得。若 $z\ne0$，至少有一枚读数非零，[忠实性](../modulus/detect.md)给出此点。这里没有从 (1) 反推 $h_j$ 有限，也没有用普通磁矩的收敛速度代替谱资料的收敛速度。
