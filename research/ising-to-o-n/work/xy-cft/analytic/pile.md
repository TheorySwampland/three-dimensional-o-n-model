# 一条真实标量臂作空间平均后有全部固定矩

**研究推导，待复核。** 在[带高度的消元](../extended/height.md#在全部真实前向段上)下工作。仍只须基点 $Q$ 无非磁三次正底。固定其整数倍率 $B$，有内端 $F_l$、外行 $G_l$ 和矩阵 $C_l$。按[同一组模板](../extended/filter.md#同一组模板的两种消元)用 $\mathscr R_l X=X-F_l C_l^{-1} E[G_l X]$，包括真空。层长 $l$ 可实，$S_l=\partial Q_{\lfloor l\rfloor}$，$m_{l,p}$ 对预测到 $S_l$ 的函数取四倍自由盒下的 $p$ 阶矩根。原格中心可平移到任一格点。

## 一阶先合计所有子位

记录[平移后一起预测 (1)](diagonal.md#高矩估计)的阵列版本。给 $1<p<\infty$，取 $\Lambda=B^k$，$k=k(p)$ 充分大。在半径 $u$ 的子壁上各有一份 $X_e$，$e\in\{0,\dots,\Lambda-1\}^3$。令 $h$ 为正整数，$c_0\le h/u\le c_1<1/16$，$c_0,c_1$ 固定。对父壁的预测有
$$
  \left\|E_\mu\left[\sum_e\vartheta_{h e}X_e
                           \ \middle|\ S_{\Lambda u}\right]\right\|_{L^p({\rm free}(Q_{4\Lambda u}))}
    \le \tfrac12 \max_e m_{u,p}(X_e)
          +C_{p,k}\max_e m_{u,1}(X_e)
          +C_{p,k}e^{-c_p H}\max_e\|X_e\|_\infty .                 \tag{1}
$$
$\mu$ 是全格真律，$H$ 是到右端的最短余量。可以对各 $X_e$ 取不同函数，且无须它们不变。确实[带高度标量投影 (3)](../trial/rate.md#带高度误差的投影)对任意有界壁输入成立，用全磁截止，随后可取不变部分也可保留整带。$X_e$ 先按所在子位投影。对已扣投影的和，一阶上界是
$$
                  \Lambda^{-\alpha}\sum_e m_{u,1}(X_e)
                               +C_\Lambda e^{-cH}\max_e\|X_e\|_\infty
$$
其中 $\alpha>3$。对 $w$ 阶矩的 $w$ 次幂，[原矩的对角项 (3)](diagonal.md#高矩估计)变成 $C_w\sum_e m_{u,w}(X_e)^w$。混合项仍按一阶和最高阶插值，最高阶可取各位置的最大值，最后以和上盖其 $w$ 次幂。低项只付 $C_{\Lambda,w}\max_e m_{u,1}(X_e)^w$。分幅取 $a=\max_e m_{u,1}(X_e)$，对一阶与最高阶的**和逐项积分**。所得最高项以
$$
                 C_{p,w}\Lambda^{-\alpha(w-p)/(w-1)}
                                         \sum_e m_{u,p}(X_e)^p
$$
上盖。用 $\Lambda^3$ 倍最大值，按[原次序](diagonal.md#分幅)选 $w,k$，得 (1)。分色数只依赖 $c_0$。允许父壁和各子壁半径有有界取整，$u$ 充分大即可。

## 单臂

给定大半径 $r$ 及 $m\ge1$，令
$$
                  l_j=B^{j-m}r,\qquad 0\le j\le m ,
$$
且这段在同一访问内部，距端点至少 $H$，$m\le\epsilon H$，$\epsilon>0$ 足够小。置
$$
               X_1=F_{l_0},\qquad X_{j+1}=\mathscr R_{l_j}X_j
                                        \quad(1\le j<m).
$$
这里 $X_m$ 就是[新臂 (1)](point.md#一条新臂)中在零中心的 $A_m$，未乘 $B^{3m}$。取任一确定实权 $|w_z|\le1$，支在 $Q_r$。有
$$
 \boxed{\quad
       m_{4r,p}\left(\frac{B^{3m}}{r^3}
                         \sum_{z} w_z\vartheta_z X_m\right)
                        \le C_p e^{-c_p m}\qquad(1\le p<\infty).
        \quad}                                                       \tag{2}
$$
$H$ 和 $\epsilon$ 只需按预选的矩及模板取。不要求 $w_z$ 的连续性。$m_{4r,p}$ 在这里用的是 $4r$ 壁及其四倍自由盒，亦可再投至任何留给该四倍盒固定余量的外壁。把 $X_m$ 换成 $X_m-E_\mu X_m$ 也有 (2)。

由[未改动的边](../extended/truncate.md#把一次额外误差传到末端)和[各腿自己的单位](actual.md#原始磁词及增长的腿数)，
$$
       m_{l_j,1}(X_j)+\|C_{l_j}^{-1}E[G_{l_j} X_j]\|
                         \le C B^{-(3+6\delta)j},
 \qquad
            \|E_\mu[X_j\mid S_{l_j}]\|_\infty\le C_1^j .             \tag{3}
$$
首层只需固定倍上盖，因为少一次消元。外行先在各互离磁腿的小壁上预测，保留到 $S_{l_j}$ 的余量，故其系数由同一一阶上盖。内制备 $F_{l_j}$ 在 $S_{l_j}$ 上预测后有固定模上盖，直接用各腿互离和[正壁预测](../aperture/principal.md#两种真实预测)。因此即使直接按上确界也有 (3) 的末式。高度误差的 $e^{-cH}e^{C m}$ 可由 $\epsilon$ 的选择吸收。两个半径间的模板定义仍保持原读数，在实际向外预测时才换成壁函数。

取整数 $h_0=\lfloor l_0/100\rfloor,\ h_j=B^j h_0$。在每个坐标把 $Q_r$ 以边长 $h_m$ 的格胞覆盖，格胞总数有共同上盖。令胞外权为零，按每个坐标模 $h_0$ 的余数拆成 $h_0^3$ 份，每份内部按 $B$ 进制递分。固定一份，某第 $j$ 层小胞的原点为该余数下的最小格点 $o$。把胞内对应的 $B^{3j}$ 个位置 $z$ 上的 $w_z\vartheta_z X_j$ 相加，投在 $o+S_{2l_j}$ 得 $Y_{j,o}$。记 $A_{j,p}$ 为这些读数在各自壁下的 $p$ 阶费用的最大值。

各 $z+S_{l_j}$ 在这张壁内。先在其上一一预测，按 (3) 用条件 Jensen 和固定比例切口，得
$$
               A_{j,1}\le C B^{-6\delta j},\qquad
                  \max_o\|Y_{j,o}\|_\infty\le C_2^j .
$$
从 $j$ 到 $j+1$，若 $X_j$ 保持不动，就是对子胞和作一次父壁预测。各层新增的 $X_{j+1}-X_j$ 是 $F_{l_j}$ 乘 (3) 的矩阵系数。先预测到 $z+S_{l_j}$，在父胞全部位置合计模长至多 $C B^{3(j+1)}B^{-(3+6\delta)j}\le C' B^{-6\delta j}$。故连续 $k$ 层时，按塔式及 (1) 有
$$
       A_{j+k,p}\le \tfrac12 A_{j,p}
                         + C_{p,k} B^{-6\delta j}
                         + C_{p,k}e^{-c_p H} C_2^j .
$$
其中 $u=2l_j,\ h=h_j$，仅在固定 $k$ 步内用粗费用传各次新项。取 $\epsilon$ 小使末项能合入中项。前 $k$ 层直接有固定模上盖，因此 $A_{m,p}\le C_p e^{-c'_p m}$。把这些胞的预测再投到 $4r$ 壁，原点距其中心至多 $r+2h_m$，四倍子盒在 $16r$ 参考内。对 $h_0^3$ 个余数求和，$h_0^3 B^{3m}/r^3\le1$，得 (2)。去均值只多同阶的一阶费用。
