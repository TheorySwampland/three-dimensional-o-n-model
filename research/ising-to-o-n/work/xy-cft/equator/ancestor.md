# 大祖先盒中的两份对数概率

**研究推导，待复核。** 保持[内部对数 (1)](columnpair.md#先还原整盒的对数)的两份实际律 $p,q$、共同 $u$ 阶指数尾势和完整环分隔。此处只在同一级上工作，盒的半径用该级格胞作单位。令 $\Lambda=B_{8R}$、$\Omega=B_{4R}$、$C=B_{2R}$，格整点中心化。只要保留固定比例余量，其它比例也一样。$1\le n\le R$ 为所选局部半径，端点所用的同一层表示为 $F_{p,l},F_{q,l}$。常数与两份格长、$R,n$ 无关。

## 同时在两律上可用的截幅

写
$$
          L_\Lambda=\log(p_\Lambda/q_\Lambda),\qquad
                  G_B=\{|L_\Lambda|\le B\},\qquad B\ge1.
$$
有两份局部项和两份外沿项
$$
 \begin{aligned}
    X_p=\sum_{l\le n}F_{p,l},\quad
    X_q=\sum_{l\le n}F_{q,l},\quad
     Z_p,Z_q\text{ 只读 }\Lambda\setminus C,\qquad
    S=\sum_{x\in\Omega}\tau_x(X_p-X_q)+Z_p-Z_q .
 \end{aligned}
$$
$\|X_p\|_{L^u(p)}+\|X_q\|_{L^u(q)}\le C_0$，$\|Z_p\|_{L^u(p)}+\|Z_q\|_{L^u(q)}\le C_0(1+R)^3$。对任意 $1<u_1<u$，
$$
   \boxed{\quad
        \|\mathbf1_{G_B}(L_\Lambda-S)\|_{L^{u_1}(p+q)}
                  \le C_1(1+R)^C e^{B/u_1-c n}.
      \quad}                                                       \tag{1}
$$
确实分别在自己的律上使用[内部对数](columnpair.md#先还原整盒的对数)。将半径截断从固定倍 $R$ 减到 $n$ 时，所加误差按层尾乘位置数。若 $n$ 大于该倍数，也可在原证明直接用 $n$，仍有固定外余量。两份误差都只读 $\Lambda$，在 $G_B$ 上换律即可。

另取 $M_x,M_Z\ge1$，把每个 $X$ 限幅到 $[-M_x,M_x]$、$Z$ 限幅到 $[-M_Z,M_Z]$，所得和写 $S_* $。用 $P=p$ 或 $P=q$ 都有
$$
 \begin{split}
  E_P |L_\Lambda-S_*|
    \le{}& C(1+R)^C e^{B/u_1-c n}\\
        &+C(1+R)^3(1+M_x+M_Z)P(G_B^c)\\
        &+C(1+R)^3 M_x\,\max_{A=p,q}P\{|X_A|>M_x\}\\
        &+C M_Z\,\max_{A=p,q}P\{|Z_A|>M_Z\}\\
        &+C(1+R)^3
                    P\!\left(\bigcup_{x,A}\{|\tau_x X_A|>M_x\}
                               \cup\bigcup_A\{|Z_A|>M_Z\}\right)
                         (1+M_x+M_Z).
 \end{split}                                                       \tag{2}
$$
直接在所有局部和外沿值都未限幅的好区域用 (1)，其余区域用 $|L_\Lambda|\le C(1+R)^3$ 和 $S_*$ 的共同上盖即可，故 (2) 中单列的第三、四行甚至可以删去。所有上盖允许在左侧乘一枚模至多一的另有观测 $\Gamma$，右侧每个事件的概率相应换为 $E_P[|\Gamma|\mathbf1_E]$，包括逐次并集上盖，只第一行保持原样。两个均值也允许分别由同一额外通道生成 $\Gamma$。最有用的是不先对并集求和，得到
$$
 \boxed{\quad
       |E_P[\Gamma\,1_{\mathcal G}(L_\Lambda-S_*)]|
                  \le C_1(1+R)^C e^{B/u_1-cn}
    \quad}                                                         \tag{3}
$$
其中 $\mathcal G$ 是 $G_B$ 与各未限幅事件之交。

## 需要另行处理的事件

设各盒有[多项式距离 (1)](overlap.md#实际假设和距离)。对 $A=p$ 或 $q$，局部限幅的坏事件在**两律**下满足
$$
 \begin{aligned}
       P\{|X_A|>M_x\}&\le C M_x^{-u}+C (1+n)^{a\rho} d^\rho,\\
       P\{|Z_A|>M_Z\}&\le C(1+R)^{3u}M_Z^{-u}
                                        +C(1+R)^{a\rho}d^\rho.
 \end{aligned}                                                      \tag{4}
$$
用各自的矩和局部概率比至多二的条件。两类事件都只用相应位置的记录，因此可以再用靠近根的局部或远离中心的处理。剩余全盒事件 $G_B^c$ 的概率仅由此法得到 $C(1+R)^{a\rho}d^\rho$。在各自前面再乘 $\Gamma$ 时，不能只从 (4) 对这个全盒事件主张相乘上盖。取 $B=c' n$、$n$ 为 $\log(e/d)$ 的充分大倍数或更大，可以让 (1) 误差任意小；这本身仍须处理两份全盒似然比的极端尾。
