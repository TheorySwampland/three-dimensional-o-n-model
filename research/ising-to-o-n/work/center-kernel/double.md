# 一份和两份端面观测的熵差

## 一　同一条件通道和两个初始律

按[较长柱](longer.md)的记号，固定横截面及端向量，转移 $T$ 按首值归一。取 $1\le k\le j/2$，$j+k\le L$。先在半长 $L$ 的真实柱中取第 $j$ 层 $X$，向内、向外各读 $k$ 步到 $U,Y$，三份边缘记为
$$
             p=p_{j-k}^L,\qquad q=p_j^L,\qquad r=p_{j+k}^L .
$$
另取半长 $L+j$ 的真实柱，以中心为 $X$，两边各读 $k$ 步。这个中心的律是
$$
               q_*=e^{-c_j} d_j^2 .
$$
两根柱从 $X$ 向内走到 $U$ 的条件核完全相同，较长柱的另一侧也有这个条件核。写成
$$
 K(x,du)=\frac{T^k(x,u)d_{j-k}(u)}{d_j(x)}d\sigma(u),\qquad
 J(x,dy)=\frac{T^k(x,y)a_{j+k}(y)}{a_j(x)}d\sigma(y)
$$
其中 $J$ 是原柱向外的条件核。令 $\pi=q_* K=p_k^{L+j}$。

给定 $X$，独立使用 $K$ 共 $m$ 次。记 $D_m$ 为所有输出的联合律在初始 $q$ 时相对初始 $q_*$ 时的相对熵，约定 $D_0=D(q\Vert q_*)$。明示地，
$$
        D_1=D(p\Vert\pi),\qquad
        D_2=D\big(\operatorname{Law}(U,U')\Vert
                                 \operatorname{Law}_*(U,U')\big),
$$
$U'$ 是给定 $X$ 后 $U$ 的独立副本。$D_m$ 对 $m\ge1$ 非减且至多为 $D_0$。

**命题。** 置
$$
 \begin{aligned}
  g_-^{(k)}&=\sum_{i=j-k+1}^j A_i-\tfrac12V_{T^{2k}}(p),\\
  g_+^{(k)}&=\sum_{i=j+1}^{j+k} A_i-\tfrac12V_{T^{2k}}(r),\qquad
  e_k=\int D(J(x,\cdot)\Vert K(x,\cdot))\,dq(x) .
 \end{aligned}
$$
两个 $g$ 非负，且
$$
 \boxed{\begin{aligned}
    D_0-D_1 &\ge 2\sum_{i=j-k+1}^j(A_i-V_0)\ge2k(R_j-V_0),\\
    0\le D_0-D_m &\le 2g_-^{(k)} \qquad(m\ge2),\\
    D_2-D_1 &\ge 2k(R_{j-k}-V_0),\\
    D(r\Vert\pi)&=D_0+e_k .
 \end{aligned}}                                                       \tag{1}
$$
这里 $V_0=V_T(p_0^L)$。因此在下面的尺度集上，一份观测后仍欠的相对熵很大，给出第二份后所欠的却已很小。

### 证明

第一行左侧为给定 $U$ 后比较 $X$ 条件律的相对熵。由[较长柱 (1)](longer.md#一两份真实路径)及其证明，这个条件比较只看起点 $X$ 的倾斜倍数 $e^{2F_j}$，换成半长 $L+j$ 的以 $X$ 为中心的真实柱给出完全相同的量。末 $k$ 个 $A_i$ 的平均不小于 $R_j$，因为 $R_{j-k}\le R_j$。

在 $q$ 下生成两份 $U$，并在每一臂补入原桥。这个从 $p$ 到 $p$ 的路径相对于原核的最优 $2k$ 步自耦合路径的相对熵正是 $2g_-^{(k)}$，见[复制外邻](replica.md#一复制一张外邻)的相同拼接。两端给定后，该最优路径和较长柱都用相同的真实桥，故只保留条件熵就得 $D_0-D_2\le2g_-^{(k)}$。对另一侧重复同一构造，得到 $g_+^{(k)}\ge0$。由前两行和[时长的凹性](../center-time/concave.md#真实端点和共同斜率)，
$$
      D_2-D_1\ge V_{T^{2k}}(p)-2k V_0\ge 2k(R_{j-k}-V_0).
$$
最后，原柱 $(X,Y)$ 相对较长柱 $(X,U')$ 的联合似然只读 $Y$，因为两份联合密度分别为 $d_j(x) T^k(x,y) a_{j+k}(y)$ 和 $e^{-c_j}d_j(x) T^k(x,y) d_{j-k}(y)$。所以两份联合律的相对熵等于末点相对熵。按 $X$ 分解即是第四行。

## 二　同一个可逆转移的一步前后

用较长柱的联合律定义反向核 $K^*$，从 $\pi$ 到 $q_*$。取
$$
          R=K^* K,\qquad
          R(u,dv)=\frac{T^{2k}(u,v)d_{j-k}(v)}{d_{j+k}(u)}d\sigma(v).
$$
于是 $R$ 关于 $\pi$ 可逆且半正定，$\pi(du)R(u,dv)$ 是两份端面记录在 $q_*$ 下的联合律。由上一节最后的似然公式，
$$
                         r K^*=q,\qquad rR=p.
$$
对 $R$ 定义在指定边缘 $m$ 停留的相对熵代价
$$
      \mathcal V_R(m)=\inf_{\Gamma\in\mathcal C(m,m)}
                           D(\Gamma\Vert m(du)R(u,dv)).
$$
这个代价使用当前 $R$ 的平稳参考律，与原始的 $V_{T^{2k}}$ 有单侧权的差别。则有精确等式
$$
 \boxed{\quad
       \mathcal V_R(rR)=D_0-D_1-2g_-^{(k)},\qquad
       \mathcal V_R(r)=e_k-2g_+^{(k)} .
 \quad}                                                             \tag{2}
$$

事实上首式中，复制内侧的路径相对较长柱的相对熵为 $D_0$。扣除第一个端面的相对熵 $D_1$ 后，便是给定该端面后对较长柱的条件路径的相对熵。在所有两端同为 $p$ 的路径中，这项条件熵最小为 $\mathcal V_R(p)$，因为给定首末面后仍可用较长柱的物理桥。复制路径超过最小值的差恰为 $2g_-^{(k)}$，改变参考律只改变固定边缘上的项。第二式则用向外的 $J$ 复制两次，此时相对较长柱的相对熵为 $D_0+2e_k$，第一端面相对熵为 $D_0+e_k$。

## 三　尺度上的必要条件

若固定中心交换异常且 $q_L=O(L\log^2 L)$，固定 $0<\theta<1/2$，在 $4\le j\le\lfloor L/6\rfloor$ 中除去 $1/j$ 权和 $O(\epsilon^{-1}(1+\log\log L))$ 的层距，剩下各 $j$ 和全部 $\theta j\le k\le j/2$ 同时有
$$
 \begin{aligned}
   D_0-D_1&\ge 2k H_j,&
     0\le D_0-D_2&\le C_\theta\epsilon k H_j,\\
   \mathcal V_R(rR)&\ge2 k e^{-\epsilon}H_j,&
     \mathcal V_R(r)&\le C_\theta\epsilon k H_j ,
                   \qquad H_j=R_j-V_0\ge c>0 .                       \tag{3}
 \end{aligned}
$$
确实[共同窗口](window.md#二所有长度共用同一批层距)给 $H_{j-k}\ge e^{-\epsilon}H_j$ 和 $g_-^{(k)}\le C k\epsilon H_j$。同时按[同一层出发的方向比较](../center-time/reverse.md#同时选出一段层距)也有 $e_k\le C_\theta\epsilon k H_j$，因给定两个端点后的桥相同。代入 (1)、(2) 即得。

因此，只要对这类真实反射核和真实输入 $r$，能在一批有足够对数权的层距上找到某个所列 $k$，证明
$$
             \mathcal V_R(rR)\le C\mathcal V_R(r)+o(k),
$$
就能排除中心异常。允许上式的 $C$ 换成 $C(\log L)^\alpha$，固定 $\alpha<1$，在 (3) 中配以 $\epsilon=(\log L)^{-\alpha'}$、$\max(0,\alpha)<\alpha'<1$ 即可。相对熵 $D(rR\Vert\pi)$ 确实不增，所需的却是指定边缘的停留代价。本文没有为该代价证明这样的增长控制。
