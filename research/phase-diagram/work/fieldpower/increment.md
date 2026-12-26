# 两种端点增量在整条路径上的比较

研究推导，待复核。沿用[全桥权重](weight.md)的符号和同阶序列。在每个起始访问 $p$ 上向任一侧逐步释放，从另一端正在增加的平方长度连续读出 $x=m_{x_p}(a)$ 和 $Q=Q_{x_p}(a)$。$Q$ 未乘回半径。设 $\Gamma$ 是任意一组所选增量，可依赖整条路径及所有平方长度；每个方向、每个 $p$ 可选不同的可测时间集。记
$$
     \omega(\Gamma)=\mathbb E_\sigma\sum_{p,\pm}\int_\Gamma d(x^4),
       \qquad
     \tau(\Gamma)=\mathbb E_\sigma\sum_{p,\pm}\int_\Gamma dQ.
$$
正反两方向都从当前点开始，是否计入第 $p$ 次释放均可。则
$$
                  \boxed{\qquad
                      \tau(\Gamma)\le C\,\omega(\Gamma)^{4/29}.
                           \qquad}                                  \tag{1}
$$
这里对删项用的是整个增量，包括从小到大跨过多个水平的一段。一个推论是，即使改用 $Q$ 的增长来选择访问对，也必须用到一个压力盒点数的位移。精确地，对任意确定的位移集合 $B$，以 $\Gamma_B$ 表示所加位置与起点之差落在 $B$ 的增量，
$$
                \boxed{\qquad
          \omega(\Gamma_B)\le C (u^{16}|B|)^{1/55},\qquad
            \tau(\Gamma_B)\le C (u^{16}|B|)^{4/1595}.
                           \qquad}                                  \tag{2}
$$
在同阶序列上 $u^{-16}\asymp(hM)^{-1}$。另外，任取 $0<\alpha<4/1595$，
$$
           \mathbb E_\sigma\sum_{p\ne q}
              (1+g_{pq})^\alpha \big(Q_{pq}-Q_{p,q-e}\big)
                     \le C_\alpha,\qquad e=\operatorname{sign}(q-p).
                                                                    \tag{3}
$$

## 对单处的角响应求 Cauchy 界

令 $X=x/r_i$，$i=x_p$，$r_i=\sqrt{a_i}$，并用 $D$ 记 $i$ 的单位角三次谐波。对任一单段的连续增加有
$$
          |X\,dQ-Q\,dX|\le\sqrt{dX\,dD}.
$$
这是[双角的每对谐波比较](../disorder/ratio.md#每一对谐波)上界在径向增加处的版本。为说明这一点，将场接到一个鬼点，单条边的导数对应插入其角差余弦。按两份角的和差分解，单层的 $s_k$ 改为
$\mathcal I_n(\sin(k\alpha_i)\sin(\alpha_l-\alpha_b))$，其中 $lb$ 是所求导的边，鬼点角取零。$2[s_k^2]$ 仍给第 $k$ 次谐波导数，$2[s_3s_1]$ 给一次谐波乘二次导数减二次谐波乘一次导数，直接展开余弦差即可。故对单条边用 Cauchy，对所有接触当前点的边和场再用一次带非负系数的 Cauchy。这一步不需要各个 $s_k$ 为正。

各谐波随释放不减，$dX/X\le dx/x$ 和 $1/X\le1/x$。所以
$$
             dQ\le Q\,\frac{dx}{x}
                              +\frac{\sqrt{dx\,dD}}{x}.             \tag{4}
$$
平方根积按同一参数上的两份导数取值再积分。各有限图中起始半径几乎处处严格正。

## 从局部到总量

只写正向，从 $p$ 开始读到 $n$，以 $\widehat x,\widehat Q,\widehat D$ 记各行的终值。由[全区间最大值](maximum.md#从一次越过到全部截断)及[桥的访问公式](bridge.md#两个方向上的总量)，
$$
       \mathbb E_\sigma\sum_p\widehat Q^2\le C u^4,\qquad
       \mathbb E_\sigma\sum_p
         \widehat D\,\mathbf1_{\widehat x\le L u}\le C L u^5
                   \quad(L\ge1).                                   \tag{5}
$$
末项是由于访问式中本有一份 $\widehat x$，用 $L u$ 替换后用单位角三荷的前缀界 $C M^4$，再除 $hM$ 即得。

先舍去 $\widehat x>Lu$ 的行，其全部 $Q$ 增量费用在期望下至多为 $C L^{-4}$，因 $\widehat Q\ge \widehat x^4$。再舍去 $x<\delta u$ 的部分，$0<\delta\le1$，由[同时截断 (1)](maximum.md)对 $\tau$ 只花 $C\delta$。

在剩余部分，第一项的积分对每行至多为
$$
                 C\widehat Q(\delta u)^{-2}
                                  \left(\int_\Gamma d(x^4)\right)^{1/2}.
$$
确实沿单调增加的 $x$ 用 Cauchy，另一个积分只需 $\int_{\delta u}^\infty x^{-5}\,dx$。第二项直接对全部行及期望用 Cauchy，第一因子用 $\int_\Gamma dx/x^2\le C(\delta u)^{-5}\int_\Gamma d(x^4)$，另一因子用 (5) 的第二项。因此加上反向后
$$
     \tau\le C\left[L^{-4}+\delta+
               \left(\delta^{-2}+\delta^{-5/2} L^{1/2}\right)
                                                \sqrt{\omega}\right].
$$
在 $\omega\le1$ 取 $L=\delta^{-1/4}$，$\delta=\omega^{4/29}$，零值用极限。$\omega>1$ 用总量界，遂得 (1)。

## 确定位移集与横向核

写 $v=u^{16}|B|$，只需 $v\le1$。在[八行乘积的加权估计](weight.md#八行乘积中的参数)中对 $B$ 内非零位移求和，得到
$$
    \int_{\Gamma_B,\ i\ne j}
        R^{-17/5}(x/u)^{11/5}\,d\mathcal D
          \le C u^{16}\sum_{d\in B}(1+G_{0d}/M^2)^{22/25}
          \le C v^{3/25}.
$$
末步由 $u^{16}s/M^2\asymp1$ 和 Hölder。再像该文一样用 $R$ 和 $u/x$ 的一次矩，给 $C v^{1/55}$。若含零位移，该项至多为 $C u^4$，可由右侧吸收。这就证明了 (2)。

最后，取 $1+g_{pq}>L$，$L\ge1$。由[横向核的正幂 (1)](weight.md)及 (1)，这部分的 $\tau$ 至多为 $C L^{-4/1595}$。按二进数求和给 (3)。结合 (1) 和 (2) 也可对一个位移集合外另有随机删选条件的增量使用相同上界。
