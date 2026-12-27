# 任意短控制的偏差由同一路径上的漂移支付

**研究推导，待复核。** 取[磁柱的移动约束 (2)](coordinate.md#两条约束)。$Y_s(0)$ 为修正的整周期磁表，$g_s(z)$ 为一步漂移，$w_s$ 为当前速度及时间尾。取三档充分小的固定正表权 $\eta_0<\eta_1<\eta_2$，以前预留了[整周期场](drive.md)的修正间距。以下在这些固定空间中作有限次运算，$\eta_0$ 与 $\eta_1$ 之间随需要可以再增加有限档。

## 从实际基点开始的解析积分

令 $h:[0,1]\to\mathbb R^r$ 是从零出发的绝对连续控制，总变差 $\rho$ 足够小。定义
$$
 \begin{aligned}
       Z_h(u)&=Y_s(0)+\int_0^u\mathfrak W(Z_h)\,dh,\\
       a_h(u)&=g_s(0)+\int_0^u\mathfrak D(Z_h)\,dh .
 \end{aligned}                                                       \tag{1}
$$
由[一次损失的幂级数](flow.md#一次损失的幂级数)，解在 $\mathbf X_{\eta_1}$ 存在，且在有界的共同小球中全纯依赖初值和控制导数。在控制不变时，$\mathbf X_{\eta_0}$ 的初值差使 $\mathbf X_{\eta_1}$ 内的 $Z_h$ 差和 $a_h$ 的非常数部分至多为初值差的固定倍。控制有拐点或来回折返也可使用，只按总变差选定共同小球。

任给固定整数 $m,N$，写 $Y^{[m]},g^{[m]}$ 为 $z$ 的 Taylor 截断，则
$$
 \boxed{\begin{split}
     &\sup_{0\le u\le1}
       \big(\|Y_s^{[m]}(h(u))-Z_h(u)\|_{\eta_2}
                      +|g_s^{[m]}(h(u))-a_h(u)|\big)\\
     &\hspace{25mm}\le C_{m,N}\left(
          \int_0^1|a_h(u)|\,|dh|(u)
                          +\rho^{m+1}+\rho w_s^N\right) .
 \end{split}}                                                         \tag{2}
$$
右侧积分可等价地换成 $|g_s^{[m]}(h(u))|$ 的积分。这里 $\rho$ 上盖只需足够小，与控制的参数速度无关。

确实由[有界乘子的意义](germ.md#有界系数的意义)，在 $\mathbf X_{\eta_1}$ 和有限行上，
$$
    \big\|\partial_z Y_s^{[m]}(z)-\mathfrak W(Y_s^{[m]}(z))\big\|
     +\big|\partial_z g_s^{[m]}(z)-\mathfrak D(Y_s^{[m]}(z))\big|
                   \le C_{m,N}\big(|g_s^{[m]}(z)|+|z|^m+w_s^N\big).
                                                                    \tag{3}
$$
对 (2) 中右边的两个系数式只需取 $0,\ldots,m-1$ 次，截去漂移乘积中的高阶部分用 $|z|^m$ 支付。从真全纯场取有限 Taylor 截断的余项也有此上盖，在输入处预留固定表权即可。

将 (3) 沿 $h$ 积分。把 $Z_h$ 与 $Y_s^{[m]}\circ h$ 的差用[相同的迭代](flow.md#一次损失的幂级数)在 $\eta_1$ 和 $\eta_2$ 之间均分 $j$ 档展开。由于线性差的算子范数至多 $C j/(\eta_2-\eta_1)$，第 $j$ 次的余项至多为共同上盖乘 $(C j\rho/(\eta_2-\eta_1))^j/j!$。累计的强空间误差在每次从其所在位置到终点有同一几何上盖，故乘一个总常数即可。再对 $\mathfrak D$ 用通常的一次导数界，得 (2) 的 $g_s^{[m]}$ 版本。用 $|g_s^{[m]}|\le |a_h|+\sup|g_s^{[m]}-a_h|$ 反代并吸收小的 $\rho$ 倍数即得所写版本。

若终点 $h(1)=\Delta p$ 是另一次实际访问，则由[全部次数的平移 (1)](coordinate.md#以实际位置为原点)，在 (2) 的末端还可把左边两多项式换成 $Y_t(0),g_t(0)$，尾改为 $C_{m,N}(\rho^{m+1}+W^N)$。特别对两条同终点控制，两个 (1) 的差至多为各自积分、$\rho^{m+1}$ 和 $\rho w_s^N$ 合计的固定倍，此处无需终点本身为实际访问。这个结论把路径的曲率误差交给**同一路径**的漂移，未把它换成两端绝对位移的低阶多项式。

## 曲率的各阶代数关系

写 $A=(Y,g)$，$\mathfrak V_i(A)=(\mathfrak W_i(Y),\mathfrak D_i(Y))$，下标表示第 $i$ 列。则
$$
        \partial_i A_s \sim \mathfrak V_i(A_s) + H_{s,i} g_s .
$$
各个 $H$ 有有界系数，允许表权损失。约定 $[\mathfrak V_i,\mathfrak V_j]=D\mathfrak V_j\mathfrak V_i-D\mathfrak V_i\mathfrak V_j$。两次求导之差给
$$
      [\mathfrak V_i,\mathfrak V_j](A_s)
            \equiv H_{s,i}\mathfrak D_j(Y_s)
                         -H_{s,j}\mathfrak D_i(Y_s)
                                         \pmod{\mathcal I_g}.       \tag{4}
$$
沿任意 $m$ 个控制方向再对括号作形式方向导数，结果属于 $g_s$ 和它直到 $m+1$ 次的所有导数生成的有界系数理想。事实上第一次按上式，随后一次 $\mathfrak V_l$ 方向导数和一次 $\partial_l$ 只差一份 $g_s$，对已得乘子使用乘积法则即可。类似地，若 $A$ 的某个全纯行在 $A_s$ 上属于 $\mathcal I_g$，则其任意 $m$ 次控制导数属于直到 $m$ 次的同一类理想。这并未在对商求导时令 $\partial g_s$ 为零。
