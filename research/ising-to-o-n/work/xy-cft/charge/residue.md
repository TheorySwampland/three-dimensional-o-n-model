# 两类离散散度相消后的四次向量

**条件推导，待复核。** 取[固定散度定标](dilation.md)的前提与模板。记
$$
    D_j=\nabla_j U_{jj},\qquad
    F_j=\sum_{i\ne j}\nabla_i U_{ij}.
$$
这里 $F$ 指三个非对角散度分量组成的向量。下面给出两份慢变因子未能同时取得正常数极限时，必有的一枚非零点插入。它只用上述两个固定格点向量作线性组合。没有直接排除此插入。

## 一条同向磁腿测试

定义
$$
      b_n(V)=\frac{64\pi}{9\Delta}
          \frac{n^4 E[V_1(0)s^1_{ne_1}s^1_{2ne_1}]}
               {E[s^1_{ne_1}s^1_{2ne_1}]} .
$$
则
$$
       b_n(D)/w_D(n)\to1,\qquad b_n(F)/w_F(n)\to-1 .                  \tag{1}
$$
确实沿第一轴在 $t e_1$ 插入 $T_{11}$，由[应力三点](../stress/diagonal.md#非零性与-ward)，配对除以两磁腿二点为
$$
       -\frac{\Delta}{4\pi(1-t)^3(2-t)^3},\qquad t<1 .
$$
在零点的一阶导数为 $-9\Delta/(64\pi)$。用[固定模板分离核差商](../stress/ratio.md)和 $T$ 的散度零即得 (1)。

令
$$
       c_n=-b_n(D)/b_n(F)>0,\qquad Z_n=D+c_n F
$$
取充分大 $n$。必有如下二者之一：

1. 存在 $c>0,\eta>0$ 使 $m_n(D+cF)\le C n^{-4-\eta}$，故[两份慢变因子](dilation.md#结论)各有正常数极限。
2. 存在 $n_k\to\infty$ 及正数 $u_k$，使得在格距 $1/n_k$ 下
   $$
             W_k=\frac{n_k^4}{u_k}(D+c_{n_k}F)
   $$
   在[点插入空间](../stress/tower.md)中有一个非零极限 $W$，满足
   $$
       \begin{gathered}
         \limsup_k m_{\lfloor v n_k\rfloor}(W_k)
                                   \le C v^{-4}\quad(0<v\le1),\\
         [W_1(0)\Phi^1(e_1)\Phi^1(2e_1)]=0,\qquad
                          u_k/w_D(n_k)\to0 .
       \end{gathered}                                                 \tag{2}
   $$
   它是内部单态、实际立方极向量，且与
   $(\partial_1 T_{11},\partial_2 T_{22},\partial_3 T_{33})$
   线性独立。因此只须排除这一个方向的正规化相消余项，不须排除一般的四次极向量。

## 差商的先验界

有
$$
     n^4 m_n(D)\le C w_D(n),\qquad n^4 m_n(F)\le C w_F(n) .             \tag{3}
$$
确实对坐标方向差商的单镜反射范数，先将模板向镜面推进到离面 $h/2$ 的位置。剩余正时间传播给法向一次差 $C/h$，切向一次差同阶由[切向谱锥](../../ward/flux/cone.md)给出。初始反射范数为 $O(h^{-3} w_A(h))$，可用两处邻域删边或[模板本身的收敛](../stress/ratio.md)。格点镜面及差商端点取整可各留固定比例余量。再在[单镜传递 (11)](../screen/crossbox.md#任意幂的传递)取指数六，用慢变因子及其倒数的任意小幂界，得 (3)。

## 在相消的组合自身上取纪录

只用二幂 $n$。固定 $M=128$，取 $n\ge n_0$ 足够大。置
$$
                   d_n=n^4 m_{n/M}(Z_n).
$$
由 (1)、(3) 有 $d_n\le C w_D(n)$，而且
$$
                      d_n/w_D(n)\longrightarrow0 .                   \tag{4}
$$
事实上在 $n^4/w_D(n)$ 单位下，相消组合的二点及其余分离核全为零，因极限正是 $-\nabla\cdot T$；每一固定比例预测有界。由[单镜消失传递](../screen/crossbox.md)得到 (4)。又有
$$
                  |c_{2n}-c_n|\,w_F(2n)\le C d_n .                  \tag{5}
$$
这是把 $b_{2n}(Z_n)$ 用半径 $n/M$ 的预测及[磁腿的一臂界](../stress/fixed.md#用一阶预测控制全分离核)上盖，再用 (1) 给的 $b_{2n}(F)$ 下界。

若 $d_n=O(n^{-\zeta})$ 对某个 $\zeta>0$ 成立，借 (5) 和 $1/w_F$ 的任意小幂上界，$c_n$ 以幂次速度收敛；极限不可能为零，因为 $c_n\sim w_D(n)/w_F(n)$。取极限为 $c$，用 (3) 代回 $Z_n$，再用 $m_l\le C m_{l'}$（$l\ge l'$）补齐二幂之间，得第一种情形。

否则选 $\rho_k\downarrow0$，取趋于无穷的二幂 $n_k$ 使
$$
            \frac{d_m}{d_{n_k}}\le (n_k/m)^{\rho_k}
                      \qquad(n_0\le m\le n_k,\ m\text{ 为二幂}).
$$
可取 $d_{n_k}>0$，因每个固定正幂乘 $d_n$ 在二幂上无界。记 $n=n_k,\ u_k=d_n$。固定 $v=2^{-j}$ 并取 $m=vn$。先按 (5) 沿中间 $j$ 步求和，全部固定比例的 $w_F$ 比值趋一，故
$$
        \limsup_k |c_n-c_m| w_F(m)/d_n\le C j .
$$
用 $Z_n=Z_m+(c_n-c_m)F$ 及 (3)，得到
$$
          \limsup_k m_{m/M}(W_k)\le C(1+j) v^{-4}.                   \tag{6}
$$
于是有每个严格大于四的次数界，可按[点插入空间](../stress/tower.md#分离核与取商)取共同分离极限。注意 $m_{n/M}(W_k)=1$，所以 $W$ 非零。同向磁腿读数严格为零，而 $\partial_1T_{11}$ 在此处有非零响应。最后一项 $u_k/w_D(n_k)\to0$ 已是 (4)。

## 借可见能带消去对数

若直接把 (6) 用在四次临界位置，线性增长的 $j$ 还没有消失。对已经选出的同一极限用[径向可见能带](../stress/energy.md#谱截断)。任一 $\epsilon>0$ 都给可见磁词配对的能量上界 $4+\epsilon$，故可见向量的谱支撑在 $[0,4]$。具体地，该文的向量 $w_1$ 在同一磁词稠密集上唯一，$w_s=s^{-\mathcal D} w_1$，$\mathcal D$ 是磁场径向生成元。因而 $s\le1$ 时 $\|w_s\|\le s^{-4}\|w_1\|$，即使不可见方向尚无此界。

取 $s=v/2$，两枚磁腿的反演向量除去各腿的 $v^{-\Delta}$ 后与 $v$ 无关。由此
$$
        \left|v^4
          \frac{[W_1(0)\Phi^1(v e_1)\Phi^1(2v e_1)]}
                  {\langle\Phi^1(v e_1)\Phi^1(2v e_1)\rangle}
        \right|\le C_W,\qquad 0<v\le1 .
$$
左端乘 $64\pi/(9\Delta)$ 正是 $|b_m(Z_n)|/d_n$ 的极限。现在不再沿 $j$ 个尺度求和，直接用
$$
                    b_m(Z_n)=(c_n-c_m)b_m(F)
$$
及 (1)，就得 $\limsup_k |c_n-c_m|w_F(m)/d_n\le C'_W$。重做 (6) 消去 $1+j$。填入相邻二幂之间得到 (2)。这里从未要求 $n^3 U_{ij}/d_n$ 有界，不能在极限中直接把 $W$ 写成某个三次局部插入的散度。
