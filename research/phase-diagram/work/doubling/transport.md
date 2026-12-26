# 同时改动一批真实边的平方根核比较

研究推导，待复核。任意有限铁磁图，固定有限 $N\ge2$。给定两根空轴 $Y,Z$，允许任意垂直于该平面的实场。$N=2$ 即零场。记
$$
        T_{xy}=\langle Y_x Y_y\rangle,\quad
        R_{xy}=\sqrt{T_{xy}},\quad
        \varphi_e=e_i+e_j\quad(e=ij).
$$
$e_i$ 是点窗。$R$ 在每个位置开平方。给定其余坐标后，两轴是圆周模型，所以 $T$ 逐项非负。

## 削弱与增加

以非负窗 $u,v$ 为测试，$r=(T u)\cdot\varphi_e$，$s=(T v)\cdot\varphi_e$，$b=T(u,v)$。则
$$
         \boxed{\quad |\partial_{J_e} b-rs|\le 4\sqrt{b r s} .\quad} \tag{1}
$$
取[双窗改键式](twin.md#一条真实边)，保留[垂直实场](ward.md#允许实平移)，其中 $G=2T$，$m_w\le4$，$w=\varphi_e$。用 $D(v)\le2G_{wv}G_{uv}$ 并除四即得。包含 $J_e=0$ 时的右导数。

考虑 $J(\lambda)=J(0)-\lambda A$，$A_e\ge0$，$0\le\lambda\le1$ 上都非负。置
$$
          B=2\sum_e A_e\varphi_e\varphi_e^{\mathsf T}.
$$
若 $R_0 B$ 的谱半径小于一，则
$$
    \boxed{\quad R_\lambda\ \le\
           \sum_{n\ge0}\lambda^n(R_0 B)^n R_0
                   =(I-\lambda R_0 B)^{-1}R_0 .\quad}              \tag{2}
$$
这里及以下核比较都逐项成立。**削弱不要求正强度下界**。同时，若沿线另有实场变化，始终留出这两轴且各点场速度的模至多 $d_i$，(2) 仍成立，只需在 $B$ 加 $\operatorname{diag}(d)$。

确实，在 $x,y$ 连通时由 (1)
$$
       \dot R_{xy}
            \le 2\sum_e A_e\sqrt{(T\varphi_e)_x(T\varphi_e)_y}
            \le(RBR)_{xy}.
$$
场速度的绝对贡献由[两表的平方根比较](../sign/julia.md)取导数得到。可先在容许改动的边上加任意小的共同正数，并加极小的连通树，再以连续性通过极限。上式右边作为非负矩阵的函数逐项保序，比较到等式的解即为 (2)。例如任取 $\lambda$ 的紧子区间使右边级数收敛。两张表有界，先在积分式取差再取正部最大值，用局部 Lipschitz 界和 Gronwall 即可。通常的多段线性或绝对连续场路径同样适用。

## 实际格边的双向版本

所有允许改动的边在全程强度至少为 $a>0$，全部点入射强度和至多 $D$。这次允许 $A_e$ 任意实号，取
$$
          B=C_{a,D}\sum_e |A_e|\varphi_e\varphi_e^{\mathsf T}
                       +\operatorname{diag}(d).
$$
在相同谱半径条件下有
$$
       \boxed{\quad
          |R_\lambda-R_0|
                  \le\sum_{n\ge1}\lambda^n(R_0 B)^n R_0 .
        \quad}                                                     \tag{3}
$$
证明只需在 (1) 中吸收 $rs$。由[空轴三点比较](../sign/bridge.md)有
$$
      T_{xi}T_{iy}\le C_D T_{xy} T_{ii}
                          \le C_D T_{xy}.
$$
在改动的边 $ij$ 上，给定 $i,j$ 外的全部自旋，$Y_i^2,Y_j^2$ 的乘积期望，与删去这两点全部入射边后的两个单点期望乘积相差有界倍数。对单个平方也如此。这里不改实场，每个所删项逐点有界。因此
$$
 T_{ij}\ge (\tanh a)\langle Y_i^2Y_j^2\rangle\ge c_{a,D}T_{ii}T_{jj},
$$
第一步用给定垂直于 $Y$ 的投影后铁磁号图的单边比较。沿 $x,i,j,y$ 用两次三点式，即得 $T_{xi}T_{jy}\le C_{a,D}T_{xy}$。四种乘积相加并对非负两端窗平均，得到 $rs\le C_{a,D} b$。故沿路径 $|\dot R|\le RBR$，用 (2) 的比较后把上界代回积分式一次，得到 (3)。

## 反平方根的边权距离

若只改动边强，取非零非负点权 $p$，记 $H_x=(Tp)_x,\ H=\max_x H_x$。给可改边取正权 $b_e$，使 $\sum_{e\ni i} b_e\le p_i$，只对这些边求和。则
$$
 \boxed{\begin{aligned}
    \sum_e b_e |\partial_{J_e} H_x|^2&\le C_{a,D} H_x^2 H,\\
    |H(1)^{-1/2}-H(0)^{-1/2}|
           &\le C_{a,D}\left(\sum_e A_e^2/b_e\right)^{1/2}.
 \end{aligned}}                                                    \tag{4}
$$
用 (1) 及 $rs\le C_{a,D}b$，这时 $u=e_x,v=p$，故 $s\le2H$，$\sum_e b_e r\le H_x$。平方并加总，即得第一式。由 Cauchy 控制沿线的导数，有限个光滑函数的最大值在几乎处处的导数等于一条取到最大值的行的导数，积分即证第二式。特别 $p=\mathbf1$、度数至多 $\Delta\ge1$ 时可取 $b_e=1/\Delta$，得到反平方根对边权二范数的体积无关 Lipschitz 界。若所有 $A_e\ge0$，只控制削弱时 $H$ 的上升，则可去掉 $a,D$ 假设及相应的常数依赖，直接用 (1) 唯一需要的一侧。

## 周期格图

在三维偶周期图，取同温同实场或零场，记 $Q_L=\sum_y R_{0y}$。对正紧逆温区间上的真实变温，有
$$
   |\partial_\beta R_{0x}|
               \le C\sum_{z} R_{0z}R_{zx},\qquad
   |\partial_\beta(1/Q_L)|\le C .                                  \tag{5}
$$
首式用 $\varphi_e$ 的两端拆开。两种异端项的加总也可直接用同端卷积控制，因为对邻点有 $T_{jy}\ge c_{a,D} T_{jj}T_{iy}$。齐次实场时，若场强没有上界，右侧的 $T_{jj}$ 可能小。此时在 (5) 第一式把卷积换成自身和六个相邻平移之和即可，第二式仍成立。场强有固定上界时 $T_{jj}$ 一致离零，首式常数允许依赖该界。

零场下，按[可和区的一致周期尾](../response/summable.md)和[发散集的识别](../../input/README.md#哪些温度必须分清)，$Q_L$ 逐点趋于 $Q=\sum_y\sqrt{\pi(Y_0Y_y)}$，在 $\mathcal D_N$ 上趋于无穷。故 $1/Q$ 在正紧温区间 Lipschitz，零集恰为 $\mathcal D_N$。这是对二点先开平方再求和得到的函数，仍未得到[磁化率本身的一次倒数界](inverse.md#一次倒数仍缺的估计)。
