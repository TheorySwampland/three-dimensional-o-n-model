# 平移耦合的格点代价与同一份开路律

本页把[各条观测带的距离](durable.md)落实到真实铁磁图中的配对路。只要观察带足够厚，就能把距离下界中的带宽替换为一类开路必须访问的不同点数。比较在原图的路律附近作出，不允许任取一条最短路代替原图。

## 一　区间和参考路

使用[两种比较](durable.md#一两种比较)任一种，假设该文 (1) 成立。给定 $0<\theta<1$，取 $w=\lfloor L^\theta\rfloor$。在 $L/8\le a<b\le L/4$、$b-a=w$ 的区间中，可取相对比例 $1-o(1)$ 的确定性区间 $(a,b)$，使下文结论同时适用。写
$$
                        U=\bigcup_{a<j<b} S_j .
$$
从 $S_a$ 均匀选一点 $x$，再均匀选其一邻点 $u$，从 $S_b$ 独立地同样选 $y,v$。在无改动的自由柱 $Q$ 上，用[带两条外腿的普通配对路](../continuity/noisy-path.md#一条带削弱参数的路)从 $u$ 走到 $v$，按 $g_{uv}/N$ 归一后为路径概率。$Q$ 连通且 $\beta>0$，该分母严格正。用 $\nu$ 表示此次混合中路的访问点集与 $U$ 的交集 $A$ 的律。只记录不同点；在同一点重复经过不再收费。也可保留所有路和参数，以下构造只按 $A$ 倾斜，因此两种记录的相对熵相同。

**定理。** 对原柱 $P_0,P_1$ 的任意共同实现 $s,s'$，令
$$
                   g_x^*=\mathbb E|s_x-s_x'|^2,\qquad x\in U .
$$
存在一份概率 $\rho\ll\nu$，使
$$
 \boxed{\quad
    D(\rho\Vert\nu)\le C\log^2(2L),\qquad
   \sum_{x\in U}
      \big(\rho(x\in A)-C\log(2L)\, g_x^*\big)_+
                                    \le C\log^2(2L).
 \quad}                                                              \tag{1}
$$
常数可依赖 $\theta,\delta,\beta,N$。$\rho$ 可依赖耦合，在总和中使用同一份 $\rho$。对不同格点逐个取可能不同的路径律不足以给出 (1)。

## 二　任意精度的记录

取[一次截断](durable.md#二只截断一次的三份律)中的 $\widetilde P_l,\lambda,\xi,r_j,b_j,M$，把 $\eta$ 固定得充分小，只依赖 $\delta$。有
$$
       \sum_{a=L/8}^{L/4-w}
                  \sum_{a<j\le a+w}b_j\le w
$$
（端点一律取内侧整数）。故除相对比例 $o(1)$ 外，每个区间都满足
$$
              \sum_{a<j\le b} b_j \le L^{-\kappa},
                      \qquad \kappa=(1-\theta)/2 .                   \tag{2}
$$
以下固定任一这种区间。

给每个 $x\in U$ 任意 $0\le t_x\le1$，只在 $U$ 中给出记录 $Y_x=\sqrt{t_x}s_x+Z_x$。由[开路的精确削弱](../continuity/noisy-path.md#一条带削弱参数的路)有
$$
    I_Q(s_{S_a};s_{S_b}\mid Y)
           \le C L^4 \mathbb E_\nu
                 \exp\left(-c_0\sum_{x\in A}t_x\right).              \tag{3}
$$
说明为何可用同一个 $\nu$。对两组点分别按固定次序用互信息链式法则，在一对 $x\in S_a,y\in S_b$ 上还条件于先前读入的点。两点不相邻。该文[条件密度交比 (3)](../continuity/noisy-path.md#两个点的条件密度)上界为其邻点 $u,v$ 间的标记路权乘常数后求和。按实际记录平均时，额外给定的点只给路加了避开的要求，可在上界去掉。给定离散路后按该文的最后一次参数估计，每个不同的访问点得因子 $1-c_0t_x$，未归一质量 $g_{uv}/N\le1$。邻点数至多六，两端面点数的乘积为 $O(L^4)$，故得到 (3)。

设
$$
         \Phi(t)=-\log\mathbb E_\nu
                               \exp\left(-c_0\sum_{x\in A}t_x\right).
$$
若 $\Phi(t)\ge C_1\log^2(2L)$，取 $C_1$ 足够大，则 (3) 乘以 $2e^M$ 仍至多 $L^{-10}$。于是[同一标签的预测 (7)](durable.md#三一个记录的预测及其噪声方差)中可直接以 (3) 替换互信息界，由 (2) 得
$$
  \mathbb E_\lambda\big[(H(s)-r_a)^2+v(s)\big]\le C L^{-\kappa},
    \quad H(s)=\mathbb E_Z \mathbb E_\lambda[\xi\mid Y],\qquad
             v(s)=\operatorname{Var}_Z(\mathbb E_\lambda[\xi\mid Y]).
$$
在任一截断边缘耦合下，由该文 (6)，两样本的 $r_a$ 之差以固定正概率大于某个正常数。同时 $v(s)\le L^{-\kappa/2}$ 及两份 $H-r_a$ 的绝对值小于任一给定正常数的概率趋一。按该文 (8) 的高斯平移公式，这迫使
$$
                  \sum_{x\in U}t_x|s_x-s'_x|^2\ge c_1\log(2L)
$$
的概率有固定正下界。分别用最大耦合回到原边缘，只损失至多 $2\eta$ 的概率。选择 $\eta$ 充分小，取期望得到
$$
 \boxed{\quad
       \sum_{x\in U}t_x g_x^*\le c_2\log(2L)
           \quad\Longrightarrow\quad \Phi(t)\le C_1\log^2(2L) .
 \quad}                                                              \tag{4}
$$
$c_2>0$ 取得比上述期望下界中的常数小。这里的精度可在已知整个耦合律后选择，不能看过两份实际样本再选。

## 三　同时选一份开路律

固定 (4) 左侧允许的全部 $t\in[0,1]^U$，记这个紧凸集为 $K$。对 $A$ 的有限状态概率表用熵变分，有
$$
        \Phi(t)=\min_{\rho\ll\nu}
          \left[D(\rho\Vert\nu)+c_0\sum_{x\in U}t_x\rho(x\in A)\right].
$$
在 $\nu$ 的支撑单纯形上，被极小化的函数连续，对 $\rho$ 凸且对 $t$ 线性。故凸极小极大定理及 (4) 给出一份 $\rho$，其相对熵和
$c_0\max_{t\in K}\sum t_x\rho(x\in A)$ 的和至多 $C_1\log^2(2L)$。后一极大值除掉 $c_0$ 后按有限线性规划对偶为
$$
      \min_{z\ge0}\left[
       z c_2\log(2L)+\sum_{x\in U}(\rho(x\in A)-z g_x^*)_+
                                                  \right].
$$
取极小的 $z$，必有 $z\le C\log(2L)$，即得 (1)。

## 四　所需的路长输入

由 (1) 对任一上述区间有
$$
     \sum_{x\in U} g_x^*
        \ge \frac{1}{C\log(2L)}
          \left[\inf_{D(\rho\Vert\nu)\le C\log^2(2L)}
                          \mathbb E_\rho |A|-C\log^2(2L)\right].     \tag{5}
$$
因每条路必走过 $w-O(1)$ 个不同点，已能恢复每个这种区间上的 $c w/\log(2L)$ 下界。若另有某个 $f(w)\ge1$ 使
$$
     -\log\nu\{|A|<w f(w)\}/\log^2(2L)\ \longrightarrow\ \infty
$$
在所考虑的区间上一致成立，则 (5) 的右侧可换成 $c w f(w)/\log(2L)$。只须将相对熵投影到短路事件，若其 $\nu$ 概率为 $p$、$\rho$ 概率为 $q$，则 $q\log(1/p)\le D(\rho\Vert\nu)+\log2$。按所有合格区间求和，每点至多重计 $w$ 次，可将[整段距离下界](durable.md)相应再乘上 $f(w)$。

上述额外前提涉及指定自由柱中穿过带的不同点数及其下尾。这里没有从平均路长推出这种下尾，也没有要求所有一般铁磁图都满足相同的路长界。
