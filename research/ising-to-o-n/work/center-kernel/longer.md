# 较长真实柱中反向读取同一段

## 一　两份真实路径

沿用[两方向的条件熵](../center-time/reverse.md)，核 $T$ 已按首值归一。横截面及端向量 $b$ 保持不变，改变半长时给层边缘加上标。写
$$
  Z=\langle b,T^{2L}b\rangle,\qquad
  a_i=T^{L-i}b/\sqrt Z,\qquad d_i=T^{L+i}b/\sqrt Z,\qquad
  p_i^L=a_i d_i,\qquad F_i=\tfrac12\log(d_i/a_i).
$$
把 $d_i$ 的定义延伸到所有 $i\ge0$。$A_i$ 表示第 $i$ 步的实层代价，$iR_i=\sum_{\ell=1}^i A_\ell=-p_i^L(F_i)$，$0R_0=0$。压力差记为
$$
          c_k=q_{2L+2k}-q_{2L}
                 =\log\frac{\langle b,T^{2L+2k}b\rangle}Z .
$$
对 $1\le k\le j\le L$ 取两份路径，
$$
 \begin{array}{lll}
  P &: \text{半长 }L,   & j,\ j-1,\ \ldots,\ j-k,\\
  P'&: \text{半长 }L+k, & j-k,\ j-k+1,\ \ldots,\ j .
 \end{array}
$$
位置都以各自的中心为零。令初始层为 $X$，末层为 $U$。有
$$
 \boxed{\begin{aligned}
       \log(dP'/dP)
          &=2 F_j(X)-2 F_{j-k}(U)-c_k,\\
       D(P\Vert P')
          &=2\sum_{i=j-k+1}^j A_i+c_k,\\
       D(p_{j-k}^L\Vert p_j^{L+k})&\le 2k V_0+c_k,\\
       \mathbb E_{p_{j-k}^L}
           D(P(\cdot\mid U)\Vert P'(\cdot\mid U))
          &\ge 2\sum_{i=j-k+1}^j(A_i-V_0).
 \end{aligned}}                                                       \tag{1}
$$
最后一行是[同一半长的比较](../center-time/reverse.md#同一对路径的两个相对熵)中的条件差额。这里将第二份的末点分布换成另一根真实柱的分布，因此整个路径的相对熵也有了精确公式。

证明时给定两端后中间的桥相同，整个密度比只需用两份端点密度
$$
          a_j(x)T^k(x,u)d_{j-k}(u),\qquad
         e^{-c_k}d_j(x)T^k(x,u)a_{j-k}(u).
$$
它们直接给出前两行。后者的末点密度为 $e^{-c_k}d_{j+k}a_{j-k}$，因而
$$
     D(p_{j-k}^L\Vert p_j^{L+k})
      = c_k+p_{j-k}^L\log(d_{j-k}/d_{j+k})
      \le c_k+p_0^L\log(d_0/d_{2k})\le c_k+2kV_0 .
$$
中间一步把 $d_{j+k}/d_{j-k}$ 写成 $d_{2k}/d_0$ 给定第 $j-k$ 层后的条件期望，末步用[自耦合检验](../center-time/concave.md#联合凸性)。对固定 $k$，该末点相对熵还随 $j$ 增加而不增，由相同的条件 Jensen 得到。最后用链式法则即得第四行。

## 二　端点平方根与条件半倾斜

把 $P,P'$ 的几何平均归一化，记为 $M$。它的两个端权分别为 $\sqrt{p_j^L}$ 和 $\sqrt{p_{j-k}^L}$，故
$$
 \begin{aligned}
 \int\sqrt{dP\,dP'}&=
      e^{-c_k/2}\langle\sqrt{p_j^L},T^k\sqrt{p_{j-k}^L}\rangle,\\
      D(P\Vert M)&=\sum_{i=j-k+1}^j A_i
               +\log\langle\sqrt{p_j^L},T^k\sqrt{p_{j-k}^L}\rangle .
 \end{aligned}                                                       \tag{2}
$$
取 $2\le j\le\lfloor L/2\rfloor$，$k\le j/2$。用 $B_k(q)=V_{T^{2k}}(q)/2$，有
$$
 \boxed{\begin{aligned}
   D(P\Vert M)-D(p_{j-k}^L\Vert M_U)
       &\le \sum_{i=j-k+1}^j A_i-B_k(p_{j-k}^L),\\
   D(P\Vert M)-D(p_j^L\Vert M_X)
       &\le \sum_{i=j-k+1}^j A_i-B_k(p_j^L).
 \end{aligned}}                                                       \tag{3}
$$
例如第一行，给定 $U$ 后 $\log(dM/dP)$ 仅依赖 $X$ 的部分是 $F_j(X)$，左侧即
$\mathbb E\log\mathbb E[e^{F_j(X)}\mid U]-\mathbb E F_j(X)$。也可直接把 $P$ 替换为给定 $U$ 后按 $M$ 抽样的路径，保持 $U$ 边缘。按[共同窗口的代价](window.md#一从一个给定的实层出发)，从 $U$ 走到 $X$ 时，这一替换节省的代价为左侧加上新 $X$ 边缘相对原边缘熵的一半。最小代价是 $B_k(p_{j-k}^L)$，故得该行。第二行只须改从 $X$ 出发，以 $-F_{j-k}(U)$ 倾斜。

由[配平代价随时长的凹性](../center-time/concave.md)，对 $k\le l$ 有 $B_k(p_l^L)\ge kR_l$，因为 $B_l(p_l^L)=lR_l$，零时刻代价为零。故在[共同窗口 (4)](window.md#二所有长度共用同一批层距)的层距上，(3) 的两个右侧都至多
$$
                       j(R_j-R_{j-k})\le Ck\epsilon (R_j-V_0).
$$
同时 (1) 最后一行至少为 $2k(R_j-V_0)$。所以当给定 $U$，从 $P$ 的条件律向 $P'$ 的条件律作指数倾斜时，走到一半的条件熵与走完整段的条件熵有很大的差距。两者都以同一个 $P$ 作第一份律并按它的 $U$ 边缘平均，差距没有借助两种历史分布的更换。

## 三　给定同一端面的相对二阶矩

设 $L_U$ 是 $M$ 相对 $P$ 的给定 $U$ 后的条件似然。由 (1)、(3) 得
$$
 \begin{aligned}
 \mathbb E\log\mathbb E[L_U^2\mid U]
    &=\mathbb E\log
      \frac{\mathbb E[e^{2F_j(X)}\mid U]}
           {(\mathbb E[e^{F_j(X)}\mid U])^2}\\
    &\ge 2\sum_{i=j-k+1}^j(A_i-V_0)
            -2\left[\sum_{i=j-k+1}^j A_i-B_k(p_{j-k}^L)\right]\\
    &=2[B_k(p_{j-k}^L)-k V_0]\ge 2k(R_{j-k}-V_0).
 \end{aligned}                                                       \tag{4}
$$
特别取 $k=1$，即使完整观察了真实外邻，给定该邻面的半倾斜似然仍须具有上述大的对数相对二阶矩。这个量与[单侧梯度预测](neighbor.md)同时出现。后者控制的是原条件律下的弱一阶变化，还未控制 (4) 的相对二阶矩。
