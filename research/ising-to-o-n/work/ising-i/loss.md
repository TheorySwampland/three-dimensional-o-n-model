# 增场前后各分块纵向方差的总变化

取有限铁磁 XY 图，支撑不交的非负纵场 $h,H$ 分别在 $A,B$ 上。记 $F,P$ 为只加 $h$ 或加 $h+H$ 的期望，下标 $\Delta$ 表示 $P$ 减 $F$。设 $Z$ 为配分，$m^P_i=\langle X_i\rangle_P$，$X_i=\cos\theta_i$。令 $D$ 为把 $A,B$ 全部固定时的混合对数增压，$W=\sum_{i\in A}h_i m_i^P$。对任意一族两两不交的子集 $C\subseteq A$，有
$$
 \boxed{\qquad
 \sum_C\left|\Delta\operatorname{Var}
             \left(\sum_{i\in C}h_i X_i\right)\right|
 \le c D [1+\log(1+W/D)]^2 .
 \qquad}                                                              \tag{1}
$$
$D=0$ 时右端取零。这里不要求各个方差差有同一符号。也可以把 $D$ 换成只将 $h$ 加倍、右场保持 $H$ 时的混合对数增压。

## 一维实区间和复邻域

固定任意 $|f_i|\le h_i$。置
$$
 R(z)=\log\frac{Z(h+zf+H)Z(0)}{Z(h+zf)Z(H)} .
$$
对 $-1\le z\le1$ 的实数，由 Ginibre 有 $0\le R(z)\le D$。在 $|z|\le1/2$ 的复盘内则有
$$
 |R(z)|\le D+c W .                                                     \tag{2}
$$
为证这个界，在 $P,F$ 两个背景分别使用[有符号纵场的行列式表示 (4)](../walsh/finite/pencil.md#对称行列式与收缩)。对有限稳定逼近，改场配分比为 $\det(I+z L U)$，其中 $L$ 实自伴，$U$ 为收缩，且 $\det(I+tL)$ 对应于用 $t|f|,-t|f|$ 分别改变正负荷变量。为保证场处于开半平面，可先将背景各加 $\epsilon>0$。$|t|<1$ 时两组变量的实部均严格为正，因此 $\|L\|\le1$。故对 $k\ge2$，
$$
 |\operatorname{Tr}(LU)^k|\le\|LU\|_{\rm HS}^2\le\operatorname{Tr}L^2 .
$$
最后一个量在逼近、再送 $\epsilon\to0$ 后为 $|f|^{\mathsf T}K|f|$，$K$ 为相应背景的横向核。由逐项非负和整体转角 Ward，这至多为 $h^{\mathsf T}m\le W$。一次项 $|\operatorname{Tr}(LU)|$ 的极限也至多为 $W$。对 $\log\det$ 用零处取零的分支并求绝对级数就得到 (2)，系数极限由有限图的角积分给出。

## 保留相对量的对数

若 $D=0$，实轴上的恒等零已给出结论。否则取 $R$ 在原点的 Taylor 多项式 $p$，次数为 $\lceil C[1+\log(1+W/D)]\rceil$，$C$ 为充分大的绝对常数。由 (2) 以及 Cauchy 估计，在 $[-1/4,1/4]$ 上的余项至多为 $D$，故多项式的绝对值至多为 $2D$。对 $p(\cos t/4)$ 在 $t=\pi/2$ 用二阶三角多项式 Bernstein 界，同[纪录的解析比较](../large-charge/record.md#解析比较只损失相对量的对数)，得到
$$
 |\Delta\operatorname{Var}(X_f)|=|R''(0)|=|p''(0)|
       \le c D[1+\log(1+W/D)]^2 .
$$
只对 (1) 中带正号的块各取独立公平符号 $\epsilon_C$，令 $f_i=\epsilon_C h_i$ 于这些块，别处为零。对符号平均恰只保留各块内方差的变化。再对负号块单独重复，得到 (1)。

## 对面内弱边的意义

若 $H$ 是唯一的另一组场，记 $T=h^{\mathsf T}K_P H$。由横向核逐项下降，分块横向方差的损失总和至多是 $h^{\mathsf T}(K_F-K_P)h=T-h^{\mathsf T}\Delta m\le T$。因此在 (1) 的每个块中，点积和的增量
$$
 \sum_{i,j\in C}h_i h_j\,\Delta\langle s_i\cdot s_j\rangle
$$
与 $(\sum_{i\in C}h_i m_i^P)^2-(\sum_{i\in C}h_i m_i^F)^2$ 之差取绝对值再对块求和，至多为 (1) 右边加 $T$。这控制了[块内全连接](local.md)在保留端场时的一阶边导数。不含人为外场的最终压强仍需另行估计。

## 任意单位向量和迹范数

还可在 (1) 中不指定分块。令 $B_0$ 为实对称矩阵
$$
 (B_0)_{ij}=h_i h_j\Delta\operatorname{Cov}(X_i,X_j),\qquad i,j\in A .
$$
则
$$
 \boxed{\quad
 \sup_{\|u_i\|,\|v_j\|\le1}
 \left|\sum_{i,j}(B_0)_{ij}\langle u_i,v_j\rangle\right|
 \le c D[1+\log(1+W/D)]^2 .
 \quad}                                                              \tag{3}
$$
可取任意有限维实 Hilbert 空间。特别地 $\|B_0\|_1=\operatorname{Tr}|B_0|$ 也满足同一上界，取 $u_i=e_i$、$v_j=\operatorname{sgn}(B_0)e_j$ 即得。

证明中把标量二次型上界记作 $L$。对 $|a_i|,|b_j|\le1$ 用 $(a+b)/2,(a-b)/2$ 作差，得 $|a^{\mathsf T} B_0 b|\le2L$。各 $u_i,v_j$ 可在互相正交的新坐标中补成单位向量，不改跨组内积。取共同标准高斯向量 $g$，令
$$
 d_{ij}=\mathbb E[\operatorname{sgn}(g\cdot u_i)
                   \operatorname{sgn}(g\cdot v_j)]
       =\frac2\pi\arcsin\langle u_i,v_j\rangle .
$$
等式由二维角度的均匀性直接得到。任意正整数 $m$ 的逐项幂 $d_{ij}^m$ 都可用 $m$ 份独立的符号积作两组实标量。因此代入双线性式后绝对值至多为 $2L$。按 $\sin(\pi d_{ij}/2)$ 的绝对收敛级数求和，得到 (3)，所增系数至多 $2\sinh(\pi/2)$。

同样取 $h_i h_j(K_P-K_F)_{ij}$ 时，用逐项符号，总绝对值之和已经至多为 $T$。故增场前后的整个中心化点积矩阵在这些向量测试下的变化都受控。

## 沿块内全连接求导

例如在 $A$ 内的每个块 $C$ 上同时增加指数 $\lambda|\sum_{i\in C}s_i|^2/(2N)$，块的点数均为 $N$，各块恰好分割 $A$。取 $h_i=t>0$ 于 $A$。令 $I(t,\lambda)=\log Z_P-\log Z_F$，每个配分都含当前的全连接。以 $m_C^P,m_C^F$ 表示各块的平均第一分量。则
$$
 \left|\partial_\lambda I
   -\frac12\sum_C (m_C^P+m_C^F)\sum_{i\in C}\Delta m_i\right|
 \le \frac{cD[1+\log(1+W/D)]^2+T}{2N t^2}.
$$
这是将前段的矩阵读数代回每条增强边的增压导数，常数自环自动抵消。由于 $\Delta m_i\ge0$，主项介于 $\partial_t I$ 乘上最小及最大的 $(m_C^P+m_C^F)/2$ 之间。还可把 $T$ 从上放大至两面初始全固定时的角曲率，因为同面全连接在该条件下是常数。不宜把右侧独自从 $t=0$ 起积分，那里需要使用真实的小场读数。
