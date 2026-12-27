# 维数三以下的根梯度也保留所有物理方向

**固定共形聚点上的研究推导，待复核。** 三维最近邻临界自由 XY。取[真实固定字母](../modulus/label.md)及[整格势谱](../modulus/packet.md)，内部两色带号置换和空间全立方群的乘积记为 $B$。本页把[维三单射](../modulus/detect.md)补到全部 $0<\lambda<3$。额外使用球内重抽和[面积半空间和](../modulus/plane.md)，不用低维积分响应的正则化。

## 结论

记 $U_\lambda$ 为能量 $\lambda$ 的真实提升，$J_\lambda$ 为[球面读数 (3)](../modulus/label.md#从一格字母读到全部有限能带)。则
$$
 \boxed{\quad
       \ker(\partial U_\lambda)=\{0\}
                \quad\text{在 }E_\lambda^B\text{ 上},\qquad
                           0<\lambda\le3 .
      \quad}                                                        \tag{1}
$$
从而在[多项式二阶层尾](../modulus/packet.md#传到根方向时保留什么)的 $B$ 不变测试上，$\partial h$ 决定全部 $J_\lambda h$，$0<\lambda\le3$。这是该文 (8) 依次比较不同实倍率的系数。常数方向本来就由根梯度消去。

以下设 $U=U_\lambda z$，$z\in E_\lambda^B$ 非零而 $\partial U=0$。由[低带的群作用](../modulus/packet.md#低能读数在一步下封闭)，$\lambda\ge2\Delta>1$，$z$ 是空间正交标量初级，内部仅要求给定的有限对称性。$J_{<\lambda}U=0$，$J_\lambda U=z$，特别 $E U=0$。按[全部有限矩的谱](../relative/variation.md#整格势在所有有限矩的谱尾)，$U$ 有任意固定有限阶的全部多项式层尾。写 $U=\sum_r U^{(r)}$，各层居中，支在格半宽 $r$ 内，可取为相邻柱投影之差。

与[维三的分离配对](../modulus/plane.md#每单位面积的配对)一样，存在 $\epsilon>0$ 使
$$
   E[U\,\tau_x U]=\|z\|^2|x|^{-2\lambda}
                         +O((1+|x|)^{-2\lambda-\epsilon})
                                    \qquad(|x|\to\infty).           \tag{2}
$$
事实上截在 $|x|/100$ 内，丢失层及截断造成的低能读数误差任意快降。两端的私有数先积分掉，每处从本地球投到半径 $c|x|$ 的球面。高于 $\lambda$ 的项在固定场上有谱隙，逐层只付支撑半径的固定幂。低态的两点按标量初级式计算。另有对单层 $U^{(r)}$ 的较粗界
$$
   |E[U^{(r)}\,\tau_x U^{(r)}]|
      \le C\|U^{(r)}\|_2^2
           \min\{1,((1+r)/(1+|x|))^{4\Delta}\}.
                                                                    \tag{3}
$$
这里用居中偶态的能量至少 $2\Delta$。这两项对同一个字母律与其私有数成立。

## 球内重抽只付边界

在格单位取欧氏球，令
$$
      S_R=\sum_{|x|<R}\tau_x U,\qquad
      \mathcal Y_R=\mathcal M(\{|y|>R\})
            \vee \sigma(\text{格胞中心在球外或球面上的私有数}).
$$
则
$$
              \|S_R-E[S_R\mid\mathcal Y_R]\|_2\le C(1+R).          \tag{4}
$$
给定 $\mathcal Y_R$ 后独立重抽球内场和所余私有数。两表 $A,A'$ 只可能在 $|x|\le R+C$ 处不同。根梯度为零及单字母正底给[有限重写的总差](../multiplication/null.md#内部重抽不必逐步估计概率比)
$$
          \sum_x \big(\tau_x U(A)-\tau_x U(A')\big)=0 .
$$
固定 $R$ 后，按层绝对二阶可和。于是 $S_R$ 的差只需用球外的项估计。第 $r$ 层的球外差只在 $R\le |x|\le R+C(1+r)$ 上有贡献。这个厚壳的点数至多 $C(1+r)^3(1+R)^2$；其中每个点距任一给定点不超过 $u\ge1$ 的计数上界可同样改为 $C(1+r)^3(1+u)^2$，按球面帽面积再加格厚即可。因 $4\Delta>2$，按 (3) 求每一行绝对和只付 $1+r$ 的固定幂。分别在两份边缘上计二阶范数，得每层的差至多 $C(1+R)(1+r)^C\|U^{(r)}\|_2$。求和并用条件独立重抽的方差公式得 (4)。

## 低于三半的情形

取 $1<\lambda<3/2$，固定 $0<\rho<1$。$Z_{u}$ 表 $z$ 在半径 $u$ 的球面芽上的**单位尺度**代表，$\|Z_u\|_2=\|z\|$，中心为零。由径向传播，
$$
                   E[Z_{\rho R}\mid\mathcal Y_R]=\rho^\lambda Z_R.
$$
所以 (4) 给
$$
            R^{\lambda-3}E[S_R(Z_{\rho R}-\rho^\lambda Z_R)]\to0 .
                                                                    \tag{5}
$$
但径向态的两侧配对给该极限为
$$
     \|z\|^2\!\left[
       \int_{|u|<\rho}\rho^{-\lambda}\,d^3u
      +\int_{\rho<|u|<1}\rho^\lambda |u|^{-2\lambda}\,d^3u
      -\int_{|u|<1}\rho^\lambda\,d^3u
                     \right]>0 .                                  \tag{6}
$$
逐项说明。先排除距两张球面小于 $\delta R$ 的壳，$\delta>0$ 固定。按 (2)，这些壳中 $S_R$ 部分的二阶范数至多 $C\sqrt{\delta}\,R^{3-\lambda}$，先取 $R$ 足够大。这用球中每行绝对和 $O(R^{3-2\lambda})$，只在本节使用。其余位置可截 $U$ 至 $c\delta R$ 半径，误差任意快降。对 $\tau_x U$ 位于半径 $vR$ 球内且留有上述余量时，
$$
            E[(\tau_x U)Z_{vR}]
                       =(vR)^{-\lambda}\|z\|^2+O_{\delta,N}(R^{-N})
                  \qquad(v=\rho,1).
$$
因为读出的是平移后局部态与无穷远初级态的系数，平移的正次项均与初级态正交。若 $\rho R+\delta R<|x|<(1-\delta)R$，则 $Z_{\rho R}$ 直接作原点处 $Z$ 的局部代表乘 $(\rho R)^\lambda$，用与 (2) 相同的展开得到
$$
        E[(\tau_x U)Z_{\rho R}]
          = (\rho R)^\lambda |x|^{-2\lambda}\|z\|^2
                                      +O_\delta(R^{-\lambda-\epsilon}).
$$
取 Riemann 和，再令 $\delta\downarrow0$，即得 (6)，与 (5) 矛盾。

## 三半及其以上的零频

先取 $\lambda=3/2$。由 (2)，$\|S_R\|_2^2\ge c R^3\log R$，可只取 $|x|<R/2$ 的行与距离在充分大固定数到 $R/4$ 之间的正尾，全部负项至多 $O(R^3)$。另一方面，固定 $0<\delta<1/2$，在半径 $(1-\delta)R$ 内的每枚 $\tau_x U$ 投到 $\mathcal Y_R$ 后二阶范数至多 $C_\delta R^{-\lambda}$。这是先截断再投到以 $x$ 为心、半径 $c\delta R$ 的球壁，和 (2) 的单端估计相同。其余厚壳按 (2) 的绝对行和至多付 $C\sqrt{\delta}R^{3/2}\sqrt{\log R}$。故 (4) 给
$$
           \|S_R\|_2\le C R+C_\delta R^{3/2}
                                 + C\sqrt{\delta}R^{3/2}\sqrt{\log R}.
$$
先送 $R$ 再送 $\delta$，得到矛盾。

对 $\lambda>3/2$，同一计算的行和有界，于是
$$
            \|S_R\|_2\le C R+C_\delta R^{3-\lambda}
                                      + C\sqrt\delta R^{3/2}.
$$
由平移不变性及绝对求和，
$$
                \sum_{x\in\mathbb Z^3} E[U\,\tau_x U]
                     =\lim_{R\to\infty}
                         \frac{\|S_R\|_2^2}{|\mathbb Z^3\cap B_R|}=0 .
                                                                    \tag{7}
$$
若 $3/2<\lambda\le5/2$，把协方差与 $\cos(p x_3)-1$ 相乘后求和。由 (7) 和谱非负，这个和非负。但固定近处只付 $O(p^2)$，(2) 的正尾在 $C\le|x|\le 1/|p|$ 且 $|x_3|>|x|/2$ 上至少扣去
$$
                       c p^2\int_C^{1/|p|} r^{4-2\lambda}\,dr .
$$
其它远处项亦非正。让 $p\to0$ 即得矛盾。

## 剩下的能量带

取 $5/2<\lambda\le3$。沿用[半空间和 (1)–(5)](../modulus/plane.md#半空间和)的定义，用本页的 $U$。横向求和的协方差 $c_m$ 由 (2) 为 $O((1+|m|)^{2-2\lambda})$，故 $\sum_m m^2 |c_m|<\infty$。由 (7)，其 Fourier 级数在零处为零，仍有该文的 Abel 极限与反射恒等式。取高度 $t$ 的纯能量 $\lambda$ 真球面代表 $F_t$，中心切向坐标为零、半径一。反射面在字母层的半步处，$t$ 以该面为起点。和[维三检测 (2)–(3)](../modulus/detect.md#先从下面的整半空间求和)完全相同，
$$
 \begin{aligned}
      (\Pi E,F_t)_\perp&=2(E_-,F_t)_\perp-2(J_-,F_t)_\perp,\\
      (E_-,F_t)_\perp&=O(t^{2-2\lambda}),\\
      \lim_{t\to\infty} t^{2\lambda-3}(J_-,F_t)_\perp
           &=\|z\|^2\int_0^\infty\!\!\int_{\mathbb R^2}
                            (|y|^2+(1+v)^2)^{-\lambda}\,d^2y\,dv>0 .
 \end{aligned}                                                       \tag{8}
$$
确实 $F_t$ 是纯标量初级，另一端只有它的共形族有贡献，低于 $\lambda$ 的任何局部项均正交。对含有全部快层尾的 $E_-$ 按局部层求和，保留 $O((1+|x|)^{-2\lambda})$。对 $J_-$ 的半空间格和取 (2) 的同一主项，另一端没有高带误差。

最后用[双侧张量的贴面界](../pulse/tensor.md)及[中面反演 (1)](return.md#外测)。对维数 $\lambda\le3$ 的空间偶标量，高度 $s\le1$ 时球面代表的矩代价 $C s^{-\lambda}$ 不超过 $C s^{-3}$。所以该贴面证明中逐档的上界及固定端的常数均可保留，仍为 $C a^{-C}s^{-1+\gamma}$ 乘联合读数上确界。接下来反演的前因子换为 $D^{-2\lambda}$，其中 $D^2=t^2+|y|^2$。按同一插值与求和，得
$$
       |(\Pi E,F_t)_\perp|
               \le C t^{-1+\kappa}\!
                      \sum_{y\in\mathbb Z^2}
                               (t^2+|y|^2)^{-\lambda+1-\kappa}
               \le C' t^{3-2\lambda-\kappa}.
$$
和式收敛只需 $\lambda>2-\kappa$。这与 (8) 矛盾，完成 (1)。上述推导也给出了维三时从 $\partial U=0$ 直接取得 (7) 的球内重抽证明。
