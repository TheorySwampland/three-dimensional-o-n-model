# 移动基底的线性两式有同一组有限柱约束的解算子

**研究推导，待复核。** 取[单输入的线性分解](source.md)，$-K\le j\le K$。势空间 $\mathcal S_j$ 及同余 $\equiv$ 如该页，$\equiv$ 只指差一份常数及三个普通单位平移差。对给定的线性泛函 $D$，以 $|D|_{p,m;j}^*$ 表使 $|D(f)|\le C |f|_{p,m;j}$ 的最小常数，在 $p,m$ 增大时该界变弱。$X=(X_1,\ldots,X_r)$ 取[固定检测柱](twostep.md#结论)。目标是在对称势 $V_j$ 和归一变化 $D_j(1)=0$ 上同时处理
$$
 \begin{aligned}
         V_{j+1}&\equiv\mathcal P_j V_j+Z_{j+1},\\
         D_j(f)&=D_{j+1}(\mathcal L_j f)
                                     +\mathcal B_j(f,V_j)+S_j(f),\\
         D_0(X)&=x .
 \end{aligned}                                                       \tag{1}
$$
$Z_i$ 为一份中心化输入，$S_j(1)=0$。记 $\|V\|_{p,m;\lambda}=\max_{|j|\le K}e^{-\lambda |j|}|V_j|_{p,m;j}$，对线性泛函类似。估计势的同余类时均给出一份实际代表。

## 给定来源求解

预定势的任意有限份目标半范数及泛函来源 $S$ 的一份连续界。可选 $Z$ 的更强固定半范数和 $D$ 的一份较弱连续界。对充分小的任何固定 $\lambda>0$，若
$$
          |x|+\|Z\|_{p',m';\lambda}+
                         \|S\|^*_{u,l;\lambda}\le H ,
$$
存在同一份线性选择，满足
$$
 \boxed{\begin{gathered}
        \|V\|_{p,m;\lambda}+\|D\|^*_{u',l';\lambda}
                                                    \le C_\lambda H,\\
       D_K=0,\qquad
       V_{j+1}=\mathcal P_j V_j+Z_{j+1}+\mathcal P_j U_j e_j,
       \qquad |e_j|\le C_\lambda H e^{\lambda K-c(j+K)} .
 \end{gathered}}                                                       \tag{2}
$$
(1) 后两式准确。$c>0$ 可在 $\lambda$ 以前固定。$Z_{-K}$ 未给时取零。有限窗上的选择与用于检验的矩及层权无关。

取[合并来源 (2)–(3)](source.md#给定一列来源)的 $f_j,W_j^0$。按[双向逆](pin.md#从有限窗读取)把 $M_{i,l}$ 在窗外补成极限，$f_j$ 在窗外补零。先解精确的双向方程
$$
                 b_j-\sum_{l\ge1}M_{j-l,l}b_{j-l}=f_j
$$
及临时约束 $J b_0=z$，$J$ 对极限中心核可逆。则 $\|b\|_\lambda\le C_\lambda(H+|z|)$。用
$$
         V_j=W_j^0+\sum_{i=-K}^{j-1} L_{i,j-i}b_i,
          \qquad
         D_j(f)=\sum_{h=j}^{K-1}
             (\mathcal B_h(\,\cdot\,,V_h)+S_h)\,
                          \mathcal L_{h:j}(f-q_j f).
                                                                    \tag{3}
$$
$\mathcal L_{h:j}$ 为从 $j$ 到 $h$ 的塔式预测。第一行遗漏的 $i<-K$ 项只在一步方程里产生
$$
                  e_j=\sum_{i<-K} M_{i,j-i} b_i ,
$$
有 (2) 末式的上盖乘 $H+|z|$。势界用[所有固定矩的列估计](subcell.md#声明)。反向预测的[全部对偶矩 (2)–(3)](duality.md#多步测试)按各支撑层相加给
$$
 \begin{aligned}
       |\mathcal L_{h:j}(f-q_j f)|_{u,l;h}
                      &\le C e^{-c'(h-j)} |f|_{u',l';j},\\
       |\mathcal B_h(\mathcal L_{h:j}f,V_h)|
                      &\le C e^{-c'(h-j)}
                                    |f|_{u',l';j}|V_h|_{p_1,m_1;h}.
 \end{aligned}                                                       \tag{4}
$$
第二行可给势另加一份固定目标，先选 $u',l'$ 或留宽余量。$u'$ 只须严格大于 $u$ 且与 $p_1$ 有 Hölder 余量。故 $\lambda<c'$ 时得到 $D$ 的上盖。在 $Z,S$ 为零时，$z\mapsto D_0(X)$ 随窗口深度趋于固定的同构，理由与[单一有号测度的校准](twoaxis.md#有号测度的反向求和)相同。具体地，$b_j$ 在固定位置趋于同一中心列，按[低带的单极](signal.md#观测的行矩阵)及[实际反向望远镜](../equator/reverse.md#将反向测试的和式还给真实磁方向)，其作用为三次响应经可逆的换基。尾由 (4) 控制。于是真正的约束 $D_0(X)=x$ 总给唯一的临时值 $|z|\le C_\lambda H$，(2) 得证。

## 已有两式时的内部估计

设在整个窗上有 (1)，给定的 $V_j$ 已选一份代表。对任意预定目标半范数及 $D$ 的一份先验连续界，设所有需要的较强势界及该连续界均至多 $B\ge1$，此处不加时间权。若
$$
               |x|+ \max_j |Z_j|_{p',m';j}
                      +\max_j |S_j|^*_{u,l;j}\le H,\qquad H\le B,
$$
则在中心固定比例的子窗 $|j|\le c_0 K$，有
$$
 \boxed{\quad
       V_j\equiv V_j^0,\qquad
            |V_j^0|_{p,m;j}+|D_j|^*_{u',l';j}
                       \le C_\lambda e^{\lambda |j|}
                                         (H+B e^{-c_\lambda K}) .
       \quad}                                                       \tag{5}
$$
$\lambda$ 可任意充分小，$c_\lambda>0$，$c_0>0$ 可在 $\lambda$ 前固定。$p',m',u',l'$ 只需固定有限数，分别用于所有窗口。这里没有先假定某个低投影是实际柱值的函数。

给 $Z_{-K}=C_{-K}V_{-K}$，用[单输入分解 (3)](source.md#给定一列来源)的下三角解 $b_j$。其所给代表与原 $V_j$ 同余，故在 (1) 的第二式完全相同。置 $O_{i,l}$ 为[有限步观测](signal.md#有限步观测的稳定性)所用的一批固定 $\mathcal B$ 柱行。按 (1) 的第二式，$\mathcal B_j(\cdot,V_j)$ 在这些行上有 $C B$ 上盖。结合 (3) 的势表示，得
$$
                 \left|\sum_{i<j}O_{i,j-i} b_i\right|\le C B .
$$
首端给的 $f_j,W_j^0$ 各有 $C B e^{-c(j+K)}$，其余给 $C H$。由[单侧左逆的吸收](couple.md#由实际柱控制系数)有 $|b_j|\le C B$，使用至 $K-1$ 即可，末层由下三角递推补出。实际上这些固定行亦可直接用原 $V_j$ 的先验连续界。

在 $-K/2\le j\le K/2$ 及双向权 $\lambda$ 下，首端 $Z_{-K}$ 的效应是 $O(B e^{-c_\lambda K})$。把 $b$ 在窗外补零，将真实矩阵补成与 (2) 相同的系数。窗外及外半窗上的方程余量在此权下同样是 $O(B e^{-c_\lambda K})$，内部的其余来源不超过 $C H$。故 $b$ 与 $J b_0$ 指定的双向齐次列之差在此权下至多 $C_\lambda(H+B e^{-c_\lambda K})$。按 (3) 的势式，在内部取相同差的代表仍有此上盖；将 (1) 的第二式从零一直传至 $K$，按 (4) 去掉末端，得到
$$
                   |D_0(X)-D_0^{\rm hom}(X)|
                                  \le C_\lambda(H+B e^{-c_\lambda K}),
$$
其中 $D^{\rm hom}$ 为上述 $J b_0$ 的齐次列按 (3) 产生的泛函。由已证的中心同构得 $|J b_0|\le C_\lambda(H+B e^{-c_\lambda K})$。再从每个内部 $j$ 用 (3) 和反向传递，末端 $D_K$ 仍只付 $C B e^{-c'(K-j)}$。取 $c_0=1/4$ 即得 (5)。本证明将趋于零的移动系数差只用于取得一致有界逆，未要求它比 $H$ 本身小。
