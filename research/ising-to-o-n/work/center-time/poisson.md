# 实际半层转移的球谐次数与独立 Poisson 上界

取有限横层 $\Lambda$，$N\ge2$，竖向核 $C_i(x,y)=e^{v_i x\cdot y}/\lambda_{0,i}$，$v_i>0$，保持常函数。$C$ 为单点核的张量积。横向势 $B$ 在前两节只需为有界实函数。令
$$
     U=e^{B/2},\quad X=U C^{1/2},\quad
     T=XX^*/\lambda,\quad G=X^* X/\lambda,\quad
     \lambda=\|X\|^2,\quad K=-\log G .
$$
按各点球谐次数表 $\mathbf l$ 的同时谱分解，次数算子记为 $\mathbf L=(L_i)$。这里处理实际半层，不展开横向势。推导待复核。

## 任意递增函数

设 $F:\mathbb N^\Lambda\to[0,\infty)$ 逐坐标不减，取独立随机变量 $Z_i\sim \operatorname{Pois}(2v_i)$。有
$$
       \boxed{\qquad
            \|F(\mathbf L)^{1/2}G^{1/2}\|^2\le\mathbb E F(\mathbf Z).
       \qquad}                                                       \tag{1}
$$
若 $F$ 是非负系数的下降阶乘展开，即
$$
       F(\mathbf n)=\sum_{\mathbf k}a_{\mathbf k}
            \prod_i n_i(n_i-1)\cdots(n_i-k_i+1),\qquad a_{\mathbf k}\ge0 ,
$$
则 (1) 右侧可改用独立的 $\operatorname{Pois}(v_i)$。乘积内 $k_i=0$ 时取一。两式在右侧有限时均为有界算子断言。

事实上，对 $s=0,1$ 将每个核展开为
$$
      C_i(x,y)=\sum_{n\ge0} C_{i,n}^{(s)}(x,y),\qquad
      C_{i,n}^{(s)}(x,y)=\frac{e^{-s v_i}}{\lambda_{0,i}}
                           \frac{v_i^n}{n!}(s+x\cdot y)^n .
$$
每项均为正定核，只支持在次数不超过 $n$ 的球谐上，且与各次投影对易。前者可用 $(\sqrt{s},x)$ 的张量幂，后者用同时旋转不变性或球面偶矩直接看出。于是作为型有
$$
     0\preceq C F(\mathbf L)
        \preceq D_s:=\sum_{\mathbf n}F(\mathbf n)
                            \bigotimes_i C_{i,n_i}^{(s)} .            \tag{2}
$$
用 $s=1$ 时，核的比 $D_1(x,y)/C(x,y)$ 是 $F$ 在独立 Poisson 变量下的均值，参数为 $v_i(1+x_i\cdot y_i)$。故逐点 $0\le D_1\le(\mathbb E F(\mathbf Z)) C$。当 $F$ 有上述阶乘展开，改用 $s=0$ 可得
$$
      \frac{D_0(x,y)}{C(x,y)}
             =\sum_{\mathbf k}a_{\mathbf k}
                              \prod_i(v_i x_i\cdot y_i)^{k_i}.
$$
其模至多为参数 $v_i$ 的 Poisson 均值。此处不要求 $D_0(x,y)$ 非负。按实核逐点控制时可先取有限个阶乘项再用正型极限，$s=1$ 时同样可先将 $F$ 截断。

将 (2) 两端乘 $U$，对向量 $f$ 取型。用 $|f|$ 和上述核比，得
$$
     \langle f, U C F(\mathbf L) U f\rangle
               \le (\mathbb E F(\mathbf Z))\,\lambda\|f\|^2 .
$$
由 $X^*=\sqrt\lambda G^{1/2}Q$ 的极分解即为 (1)。在 $f\ge0$ 时还有更直接的概率表述。对非零的 $g=C^{1/2} f$，用 $\|\Pi_{\mathbf l}g\|^2/\|g\|^2$ 作为次数表分布，$\Pi_{\mathbf l}$ 是次数表投影。按 (2)，对此分布的 $F$ 均值亦至多为同一 Poisson 均值。这适用于真实正整数步的自由半柱向量，因为[半层竖向平方根保正](kinetic.md#分数次幂与复时间小位移)。

## 占据与能量

用 $\Pi_{\mathcal A}$ 表示任一向上封闭次数事件的投影。于是
$$
  \|\Pi_{\mathcal A} G\Pi_{\mathcal A}\|
           \le\Pr(\mathbf Z\in\mathcal A),\qquad
  \|\Pi_{\mathcal A}\mathbf1_{\{K\le E\}}\|^2
           \le e^E\Pr(\mathbf Z\in\mathcal A).
$$
例如要求指定点集 $S$ 上每点都不是常数球谐时，第一个上界为 $\prod_{i\in S}(1-e^{-2v_i})$。更一般地对 $t_i\ge0$，
$$
       \left\|\exp\!\left(\tfrac12\sum_i t_i L_i\right)G^{1/2}\right\|^2
          \le \exp\!\left(\sum_i v_i(e^{t_i}-1)\right).              \tag{3}
$$
这里用 $e^{tn}=(1+(e^t-1))^n$ 的阶乘展开。等价地，
$G\preceq \exp(\sum_i[v_i(e^{t_i}-1)-t_i L_i])$，因而
$$
                 K\succeq\sum_i[t_i L_i-v_i(e^{t_i}-1)] .
$$
对数型序可先加正标量再取极限。此式允许逐点选择 $t_i$，但不是把每个谱点各自的最优值代入算子序。

## 短时间导数中可以整体截掉的次数表

回到[普通自由柱](endpoint.md)的记号，竖向强度固定，$K$ 和 $G$ 如上。半步采样时写
$$
         u_j=X^* T^j b/\sqrt\lambda,\qquad
         \|u_j\|^2= Z_{2j+1},\qquad u_j=G u_{j-1}.
$$
若 $a=k-1/2$ 为正半整数，$a\le L/4$，则 $m=L+k-1,\ j=L-k$。对[真实半层插入](../ising-ii/prism/layer.md#一步插入)的有界算子 $M_0$，各阶导数是
$$
 \frac{f^{(l)}(a)}{l!}
  =\sum_{p+q=l}\frac{(-1)^p}{p!q!}
         \frac{\langle K^p u_m,M_0 K^q u_j\rangle}{Z_{2L}}           \tag{4}
$$
的形式。负半整数交换两端或改用伴随。设一个向上封闭事件的 Poisson 概率为 $\delta$，则在 (4) 中把每一个 $K^p u_i$ 换成
$(I-\Pi_{\mathcal A})K^p u_i$，总误差至多
$$
      2\|M_0\|\,4^l \sqrt\delta\,
            \frac{\sqrt{Z_{2m-1}Z_{2j-1}}}{Z_{2L}} .                 \tag{5}
$$
确实 $K^p u_i=G^{1/2} K^p G^{1/2}u_{i-1}$，且
$\|K^p G^{1/2}\|\le 2^p p!$。应用 (1)，再对两边作一次望远镜并求和即可。此估计只投影真实导数向量，没有用压缩矩阵的对数替代 $K$。

由[端部压强](../ising-ii/center.md#结论)的斜率界，(5) 的分式至多 $e^{C M(1+|a|)}$，其中 $M=O(\log^2 L)$。特别，令 $m_L=C_0 L\log(2L)$，$C_0$ 足够大，取事件
$$
                     \mathcal A=\{\max_i l_i\ge m_L\}.
$$
独立 Poisson 尾界给 $\delta\le A(2ev/m_L)^{m_L}$。故在全部 $l=O(\log^3 L)$、$|a|\le L/4$ 的[有限阶检验](../ising-ii/prism/comb.md#有限阶的版本)中，舍去整个该事件的误差至多 $\exp(-c L\log^2 L)$。若只需 $|a|\le L^\eta$，固定 $0<\eta<1$，可改用 $m_L=C_\eta L^\eta\log(2L)$。

这些估计消去指定点上同时很高的角频，也容许不对每个点逐一取上界，而直接检查任意向上封闭的稀有次数事件。剩余的低次数表仍可能分布在整个横截面，(5) 自身不足以得到短线段判据。
