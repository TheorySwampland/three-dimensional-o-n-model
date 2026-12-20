# 插入一次平稳停留与一步似然的反向变化

本页把中心异常与[一步端部似然](fisher.md)的增量直接联系起来。固定一个真实自由柱，先不要求横截面和长度的关系。转移 $T$ 逐点严格正且半正定，取首值一；层先验为概率 $\sigma$，两端使用同一个正向量 $b$。记
$$
 Z_n=\langle b,T^n b\rangle,\quad
       a_i=T^{L-i}b/\sqrt{Z_{2L}},\quad d_i=a_{-i},\quad p_i=a_i d_i,
$$
$$
      B_i=\log(a_i/a_{i-1}),\quad M_i=p_iB_i,\quad
             m_{i+1}=M_{i+1}-M_i,\quad V_i=V_T(p_i).
$$
$V_T$ 用[自耦合的代价](action.md#记号)。用 $P$ 表示原柱 $[-L,L]$，$P'$ 为它移到 $[1-L,1+L]$ 的版本，$Q$ 为 $[-L,1+L]$ 上的自由柱。$X_j$ 是第 $j$ 层，取带符号位置。总变差为最大事件差。

## 一　逐层下界

**定理。** 固定 $1\le i<L$。假设
$$
              \|P_{[-i,i+1]}-P'_{[-i,i+1]}\|_{\rm TV}\ge\delta>0 .
                                                                    \tag{1}
$$
则有 $c_\delta,C_\delta>0$ 使
$$
  \boxed{\qquad
       V_i-M_i\ \ge\
         c_\delta\log\left(1+\frac1{m_{i+1}}\right)-C_\delta.
  \qquad}                                                           \tag{2}
$$
还可在 $m_{i+1}\le c_\delta$ 时保证
$$
   \boxed{\qquad
        P\{B_i(X_i)-B_{i+1}(X_i)\ge c_\delta\}\ge c_\delta .
   \qquad}                                                          \tag{3}
$$
这两个 $B$ 在**同一张实层的同一个构形**上读取。相反，在原路径相邻两层上，
$$
      \mathbb E_P|B_{i+1}(X_{i+1})-B_i(X_i)|
                                  \le m_{i+1}+\sqrt{2m_{i+1}} .     \tag{4}
$$
各常数不随转移核、截面或位置改变。特别地，(1) 迫使 $m_{i+1}>0$。

## 二　用镜像分辨两份端部似然

在 $[-i,i+1]$ 上 $P,P'$ 相对于 $Q$ 的密度分别为
$$
        r=\frac{Z_{2L+1}}{Z_{2L}}e^{B_{i+1}(X_{i+1})},
     \qquad r'=\frac{Z_{2L+1}}{Z_{2L}}e^{B_{i+1}(X_{-i})}.
$$
只须将窗以外的层积分掉。$Q$ 关于 $1/2$ 对称，反射将这两份密度互换。令 $\varphi(t)=\tanh(t/2)$，则
$$
 \begin{aligned}
  \mathbb E_P \varphi\big(B_{i+1}(X_{i+1})-B_{i+1}(X_{-i})\big)
     &=\tfrac12\int \frac{(r-r')^2}{r+r'}\,dQ\ge\delta^2 .
 \end{aligned}                                                       \tag{5}
$$
等号用反射，不等号用 Cauchy 和 $\int|r-r'|dQ\ge2\delta$。

以 $\widehat Q$ 表示先按 $p_i$ 抽 $X_i$，再按 $Q$ 的条件律抽 $X_{i+1}$ 的两层律。写 $U=X_i,V=X_{i+1}$，则
$$
 d\widehat Q=p_i(u)T(u,v)\frac{a_i(v)}{a_{i-1}(u)}
                                      d\sigma(u)d\sigma(v),\qquad
        \log\frac{dP_{i:i+1}}{d\widehat Q}=B_{i+1}(V)-B_i(U).        \tag{6}
$$
故 $D(P_{i:i+1}\Vert\widehat Q)=m_{i+1}$。对数密度比的负部期望至多为总变差，见[同向移窗 (6)](shift.md#二同一边缘的梯度)。这证明 (4)。

由于 $\varphi$ 的 Lipschitz 常数为 $1/2$，若 $m_{i+1}$ 小于只依赖 $\delta$ 的正常数，(5) 的第一项换成 $B_i(X_i)$ 后仍有期望至少 $\delta^2/2$。另外
$$
                 \mathbb E_P \varphi(B_i(X_i)-B_i(X_{-i}))=0
$$
由 $P$ 关于零的反射不变性即得。两式相减，用 $\varphi$ 不减、振幅至多二，得
$$
       \delta^2/2\le \delta^2/4+
           2P\{B_i(X_{-i})-B_{i+1}(X_{-i})\ge\delta^2/2\}.
$$
因 $X_{-i},X_i$ 同律，证明 (3)。

## 三　用正自耦合放大稀有事件

记 $\Gamma=\Gamma_{p_i,p_i}$ 为 $T$ 的平稳自耦合，其密度为 $\alpha(u)T(u,v)\alpha(v)$，$\alpha\,T\alpha=p_i$。给定 $(U,V)\sim\Gamma$，则
$$
             D(\Gamma\Vert\widehat Q)=V_i-M_i .                     \tag{7}
$$
确实由 (6) 右端是 $2p_i\log\alpha-p_i\log p_i-M_i$。也可将它看作在原柱到达 $i$ 后，用该自耦合插入一次停留，与 $Q$ 从同一层开始的真实一步所作的比较。

对任意集合 $E$，由 $T$ 半正定及 Cauchy 不等式，
$$
        \Gamma(E\times E)\ge\Gamma(E\times\text{全空间})^2=p_i(E)^2 .
$$
取 $E$ 为 (3) 的单层构形事件。由交换对称性，以上同落在 $E$ 的质量中至少一半满足 $B_i(U)\ge B_i(V)$。故
$$
       \Gamma\{B_{i+1}(V)-B_i(U)\le-c_\delta\}
                                 \ge c_\delta^2/2 .
$$
另一方面令 $z=dP_{i:i+1}/d\widehat Q$，相同事件在 $\widehat Q$ 下的概率至多
$$
       \frac{m_{i+1}}{1-(1+c_\delta)e^{-c_\delta}},
$$
因为 $z\log z-z+1$ 在 $0\le z\le e^{-c_\delta}$ 上至少为该分母。将 (7) 的两份概率都投影到此事件，得到 (2)，较大的 $m_{i+1}$ 调整 $C_\delta$ 即可。

## 四　通常区间和偶数步

对三维真实球面自由柱，横截面 $A\le C_0 L^2$，若某个固定中心窗给出 (1) 的总变差下界，则所有包含该窗的位置 $i$ 都可用同一 $\delta$。由[一步熵和](fisher.md#五对实层求和)，$\sum_{2\le j\le L/3}m_j\le C\log^2(2L)$。因此对任意固定 $\epsilon\in(0,1)$，在到 $L/3-1$ 为止的上述位置中，除至多 $C L^{1-\epsilon}\log^2(2L)$ 个位置外，
$$
                          V_i-M_i\ge c_\delta(1-\epsilon)\log L-C_\delta .
                                                                    \tag{8}
$$
在每个大二进区间中也可分别使用此计数。例如 $l\ge L^d$，$d>0$ 固定，$[l,2l]\subset[1,L/3-1]$ 时，除去相对比例 $O(l^{-\epsilon}\log^2(2L))$ 的位置，(8) 的对数可用 $\log l$。

还有不另作定标的多步版本。令 $1\le k\le L-i$ 且 $i\ge1$，将 $P'$ 换成向正向平移 $k$ 步的原柱，将 $Q$ 换成正向延长 $k$ 步的柱。在 $[-i,i+k]$ 上假设 (1)，定义
$$
    b_{t,k}=\log(a_t/a_{t-k}),\qquad
    \mu_{t,k}=p_t b_{t,k},\qquad
                  d_{i,k}=\mu_{i+k,k}-\mu_{i,k}.
$$
则有
$$
       V_{T^k}(p_i)-\mu_{i,k}
                 \ge c_\delta\log(1+1/d_{i,k})-C_\delta .           \tag{9}
$$
事实上两份密度现在用 $b_{i+k,k}$，关于位置 $k/2$ 反射。把 $i$ 至 $i+k$ 之间的层先积分掉，(6) 中转移换成 $T^k$，指数差变为 $b_{i+k,k}(V)-b_{i,k}(U)$。$T^k$ 仍半正定且首值一，余下证明相同。偶数 $k$ 且 $i\ge k/2$ 时，$\mu_{i,k}$ 就是[多步位移](shift.md#三偶数步的移动)的 $k M_{i,k}$。

(8) 从单层代价中扣除了端面似然本身的期望。它没有从 $V_i$ 中扣去半尺度代价 $R_{\lfloor i/2\rfloor}$。因此仍不能把不同尺度的右端直接累加成对 $V_{\lfloor L/3\rfloor}$ 的下界。
