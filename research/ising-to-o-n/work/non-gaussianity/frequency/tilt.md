# 整批开链的对数矩母函数只付一次真空误差

**研究推导，待复核。** 按[固定条数的开链 (1)](batch.md#含一枚指定特征值的公式)取 $k$ 条真实普通桥总时间的任一极限 $L(v)$。零场，固定 $N\ge3$，W、可积二荷纪录。令 $B=B_v$，$L=L(v)$，允许 $v$ 变号。以下常数可依赖窗和共同分离极限，不依赖 $k$ 和极限分支。**不需要牛顿核。**

## 一致比较

存在 $r>0$、$C<\infty$，使对所有 $k\ge1$ 和 $|z|\le r$，
$$
 \boxed{\begin{aligned}
    \left|\mathbb E_k e^{z L}-B(z)^k\right|
          &\le C |z|^N B(\Re z)^k,\\
    \left|\log\mathbb E_k e^{u L}-k\log B(u)\right|
          &\le C |u|^N \qquad (u\in\mathbb R,\ |u|\le r).
 \end{aligned}}                                                      \tag{1}
$$
以[参考桥](../polar/jordan.md#参考段及相互奇异)的独立积作比较，对数费用既不随桥数累积，又在剂量趋零时保留第 $N$ 阶。这里只求总时间分布，各条真实桥尚未证明独立。收敛次序是每个固定 $k$ 先取格距极限，再比较所有 $k$。

关键是有 $\eta>0$ 使对小实 $u$，
$$
          \mathbb E_k[e^{uL+\eta\|\widetilde D(v)\|}]
                                      \le C B(u)^k .               \tag{2}
$$
若直接把 $e^{uL}$ 与末图误差作 Cauchy，会把 $B(u)^k$ 换成 $B(2u)^{k/2}$。证明取
$$
      T(u)=\operatorname{diag}
          (u,c_0-u/(N-1),-c_0-u/(N-1),-u/(N-1),\ldots,-u/(N-1))
$$
中 $c_0>0$ 充分小，落在[批公式 (1)](batch.md#含一枚指定特征值的公式)的范围。$u=0$ 时实正交共轭轨道的凸包在无迹实对称矩阵空间含零点邻域。事实上坐标差及其在各平面上的四十五度转角给一组生成元及其负号。取这组有限转角 $O_i$，缩小 $|u|$ 的范围，仍有
$$
             \max_i\operatorname{tr}(O_i T(u) O_i^{\mathsf T} A)
                                \ge\eta\|A\|
$$
对所有无迹实对称 $A$ 成立。代入 $A=\widetilde D(v)$，指数上界用有限项的和，按给定全部时间后的转动不变性将每项都转回 $T(u)$，再用批公式即得 (2)。

现在采用[相位消圈](../insert/phase.md#每张余图上都没有少于-n-枚标记的被动圈)的
$T_*=\operatorname{diag}(1,\omega,\ldots,\omega^{N-1})$，$\omega=\exp(2\pi i/N)$。循环置换坐标使 $T_*$ 只变一个 $\omega$ 因子，故余图上 $\widetilde D_{T_*}(v)^j$ 在任何时间筛选后期望为零，除非 $N\mid j$。原图同理。于是由批公式、(2) 和指数的 Taylor 余项，
$$
 \begin{aligned}
 \mathbb E_k e^{zL}
      &= M_v(zT_*) B(z)^k
           +O\!\left(|z|^N\mathbb E_k
                e^{(\Re z)L+\eta\|\widetilde D(v)\|}\right),\\
 M_v(zT_*)&=1+O(|z|^N).
 \end{aligned}
$$
所取 $|z|$ 足够小，$N$ 阶余项的固定多项式也由 $\eta$ 吸收。$|B(z)|\le B(\Re z)$ 可用参考段的时间积分，或将批公式中的 $T$ 取 $z\,\operatorname{diag}(1,-1,0,\ldots)$，取绝对值后用实部公式，再取 $k$ 次根送 $k\to\infty$。由此得 (1)。

## 微小实剂量下的时间涨落

置 $\Lambda=\log B$，取零点附近的解析分支。对任意固定 $j\ge1$，$\kappa_j$ 表累积量，有
$$
 \begin{aligned}
   \kappa_j(L)&=k\Lambda^{(j)}(0) &&(j<N),\\
   |\kappa_j(L)-k\Lambda^{(j)}(0)|
                      &\le C_j k^{(j-N)/2} &&(j\ge N).
 \end{aligned}                                                       \tag{3}
$$
确实在 $|z|\le c/\sqrt k$ 上，$B(\Re z)^k/|B(z)|^k$ 有界，因为 $\Re\Lambda(z)-\Lambda(\Re z)=O(|\Im z|^2)$。由 (1) 取对数再用 Cauchy 即得。尤其 $N$ 阶的总差有界，$N+1$ 阶的总差是 $O(\sqrt k)$。

更直接地，对每个固定 $A$，
$$
     \sup_{|t|\le A}
      \left|
      \frac{\mathbb E_k e^{t (L-k\Lambda'(0))/\sqrt k}}
            {\exp(k(\Lambda(t/\sqrt k)-t\Lambda'(0)/\sqrt k))}
                 -1\right|\le C_A k^{-N/2}                          \tag{4}
$$
在充分大的 $k$ 成立，$t$ 可取复数。故中心化总时间有正态极限，均值和单位条数方差为
$$
   \Lambda'(0)=\alpha\int v p_f^2,\qquad
   \Lambda''(0)=2\alpha^2(vp_f,vp_f)_G
                              -\alpha^2\big(\int v p_f^2\big)^2 .
$$
固定有限个实窗用线性组合即得联合极限。若只取实剂量，(1) 还给小邻域上的极限 $k^{-1}\log\mathbb E_k e^{uL}=\Lambda(u)+O(k^{-1}|u|^N)$。这个结果未在 $k=1$ 处消掉第 $N$ 阶误差。
