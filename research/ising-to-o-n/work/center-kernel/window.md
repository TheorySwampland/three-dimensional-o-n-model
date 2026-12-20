# 同一层距上所有长度的路径熵

## 一　从一个给定的实层出发

取[层边缘变分](action.md)中的 $T,\lambda,p_j,a_j,R_j,\Delta_j,V_j$。固定 $j$，以 $q=p_j$ 为起点。在给定起点边缘 $q$ 的所有长 $k$ 路径律 $Q$ 上，记末点边缘为 $m_Q$，定义
$$
 \mathcal C_k(Q)
   = D(Q\Vert\sigma^{\otimes(k+1)})
       -\tfrac12[D(q\Vert\sigma)+D(m_Q\Vert\sigma)]
       -\mathbb E_Q\sum_{i=1}^k\log T(X_{i-1},X_i)+k\log\lambda .
$$
只对有限熵路径使用这个公式。$V_{T^d}$ 表示[单层代价](action.md#记号)，核取 $T^d$，首值取 $\lambda^d$。令
$$
              B_k(q)=\tfrac12 V_{T^{2k}}(q).
$$
取从 $q$ 到 $q$ 的最优 $2k$ 步路径，保留前 $k$ 步，记成 $P^{(k)}_q$。则
$$
 \boxed{\quad
  \mathcal C_k(Q)-B_k(q)
       =D(Q\Vert P^{(k)}_q)
                 -\tfrac12D(m_Q\Vert m_{P^{(k)}_q})
       \ge \tfrac12D(Q\Vert P^{(k)}_q).
 \quad}                                                             \tag{1}
$$
特别 $B_k(q)$ 是以上只给定起点时的最小值。证明时以 $\alpha$ 表示 $q$ 在 $T^{2k}$ 下的自耦合配平测度，$a=d\alpha/d\sigma$。$2k$ 步最优路径是在两端给定后按 $T$ 补桥，密度为两端 $a$ 相乘再乘全部 $T$。故 $m_{P^{(k)}_q}$ 的密度为 $(T^k a)^2$，而前半段的联合密度为
$$
          a(x_0)\left[\prod_{i=1}^k T(x_{i-1},x_i)\right](T^k a)(x_k).
$$
代入相对熵即得等号，末点投影给不等号。

令 $Q_{j,k}^\pm$ 表示从原柱的第 $j$ 层向外或向内连续读 $k$ 步的真路径，正号表示向外，$1\le k\le\min(j,L-j)$。另令 $Q^0_{j,k}$ 为以 $q$ 的 $T$ 自耦合反复走 $k$ 步的平稳链。由分段最优性和 Markov 拼接，
$$
 \begin{aligned}
 \mathcal C_k(Q_{j,k}^+)&=(j+k)R_{j+k}-jR_j,\\
 \mathcal C_k(Q_{j,k}^-)&=jR_j-(j-k)R_{j-k},\\
 \mathcal C_k(Q_{j,k}^0)&=kV_j .
 \end{aligned}                                                      \tag{2}
$$
若 $j=k$，取 $(j-k)R_{j-k}=0$。写 $j=mk+\ell,\ 0\le\ell<k$。将两份镜像 $q$ 之间原来的 $2j$ 步改成 $m$ 次上述 $2k$ 步自耦合和 $2\ell$ 次 $q$ 的单步自耦合，得
$$
              kR_j-\tfrac\ell m(V_j-R_j)\le B_k(q)\le kV_j.           \tag{3}
$$
其中下界是 $2jR_j\le 2mB_k(q)+2\ell V_j$，上界由 (1)、(2) 得到。即使 $k$ 不整除 $j$，下界中损失的也只是单步差 $V_j-R_j$ 的一个倍数。

## 二　所有长度共用同一批层距

设沿一列柱 $q_L=O(L\log^2 L)$，且[中心受控插入](action.md#四读出中心插入)的交换差有严格正下界。这里 $q_L$ 为端部对数配分。置
$$
   H_j=R_j-V_0,\qquad J=\lfloor L/2\rfloor .
$$
则 $H_1\ge c>0$，$H_j$ 非减，由[对数求和](alternate.md#三一个对所有分解都适用的判据)，
$$
           u_i=\log(H_i/H_{i-1})\ge0,\qquad
           \sum_{i=2}^J u_i\le 2\log\log L+C .
$$
取任意 $0<\epsilon\le1$。在 $4\le j\le\lfloor J/2\rfloor$ 中，除掉 $1/j$ 权和至多 $C\epsilon^{-1}(1+\log\log L)$ 的集合，余下各 $j$ 对**每个** $1\le k\le j/2$ 同时满足
$$
           \sum_{i=j-k+1}^{j+k} u_i\le \epsilon k/j .                 \tag{4}
$$
为证此点，按 $2^a\le j<2^{a+1}$ 分组，每个失败位置保留一个见证区间。按长度从大到小选出两两不交的见证区间，遇已选区间相交即略去。所有失败位置都在选中区间的三倍扩张内，故个数至多所选长度和的绝对常数倍。每个选中区间的长度 $2k$ 小于 $2^{a+2}\epsilon^{-1}$ 乘其中 $u_i$ 之和。乘回权 $2^{-a}$，用所有见证区间都在 $[2^{a-1},3\cdot 2^a]$ 内，对 $a$ 求和即得结论。

在这些 $j$ 上，由 $H_j\ge H_{j-1}$、$R_j-R_{j-1}=\Delta_j/j$ 与 (4)，
$$
    0\le V_j-R_j\le 2\Delta_j\le 2\epsilon H_j,\qquad
    0\le R_{j+k}-R_{j-k}\le C\epsilon(k/j)H_j .
$$
第一式用 $a_j\ge(V_j+R_{j-1})/2$。于是 (1)–(3) 同时给出
$$
 \boxed{\quad
     D(Q^e_{j,k}\Vert P^{(k)}_{p_j})\le C k\epsilon H_j
       \qquad(e=-,+,0,\quad 1\le k\le j/2).
 \quad}                                                             \tag{5}
$$
例如 $e=+$ 时 $\mathcal C_k(Q^+_{j,k})-kR_j=(j+k)(R_{j+k}-R_j)$，$e=-$ 时差为 $(j-k)(R_j-R_{j-k})$，(3) 的余项至多 $k(V_j-R_j)$。取 $\epsilon=(\log L)^{-\alpha}$，固定 $0<\alpha<1$，例外集合的权和是 $o(\log L)$。

## 三　观测整个窗口

对每个 $k$，(5) 的三份路径有共同的起点边缘和同一个参考路径。可同时在任意子步上按相同的条件核补入[逐点场](common.md)或[高斯场转移](mehler.md)，(5) 左侧不变。舍去部分读数，左侧不增。特别地，在原实层链上给定起点 $Y$，取剩下的 $k$ 层组成向量 $X$，用任何固定矩阵 $A$ 定义信号 $S=AX$。给定 $X,Y$，读出 $Z_t=tS+W_t$，$0\le t\le1$，$W$ 为独立标准布朗运动。对各路径 $Q^e_{j,k}$ 和 $P^{(k)}_{p_j}$ 分别算后验均值
$$
 b^e_t(y,z)=\mathbb E_e[S\mid Y=y,Z_t=z],\qquad
 b^*_t(y,z)=\mathbb E_*[S\mid Y=y,Z_t=z].
$$
有
$$
    \int_0^1\mathbb E_e|b^e_t(Y,Z_t)-b^*_t(Y,Z_t)|^2dt
                            \le C k\epsilon H_j .                    \tag{6}
$$
确实观测相对于独立布朗运动的路径密度为
$$
      \mathbb E\left[e^{S\cdot Z_t-t|S|^2/2}\mid Y\right]
$$
其中只按给定 $Y$ 后原来的信号律积分。对两份密度的对数比用 Itô 公式，$Z$ 在 $e$ 律下的漂移是 $b^e$，故对数比的期望为 (6) 左侧的一半。用观测的数据处理及 (5) 即可。信号在各固定柱和固定矩阵下有界，此处没有要求其界对 $L$ 一致。

(6) 容许同时观测整段或只观测某些格点，且 (4) 的例外集合不依赖这些选择。每一项比较都在同一条已经观测到的路径上计算两个后验。对[同步观测](../center-plane/geodesic.md#给定共同中层的同步观测)所需的两条不同轨道，(6) 本身未控制误差从一个时刻到下一时刻的放大。另需注意 $P^{(k)}_{p_j}$ 随 $k$ 变化，一般不能把它们视为某一条长路径的前缀。
