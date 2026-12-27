# 任意强度的两端串接图上控制圆周偶矩

研究推导，待复核。仍用[一束场](../turn/ladder.md#一束场)的 $S,T,H_n,p$。这里给出一类不要求[删路和](trail.md)有界的图，包含任意树。证明保留未加场的真实配分。所允许的每一段可以是任意两端网络。

## 图与结论

在 $T=\cos(\theta_x-\theta_y)$ 的两端之间取点列
$$
                   x=v_0,\ v_1,\ldots,v_L=y .
$$
原图由以下子图拼成，各自顶点除指定公共点外全不同。

* 第 $j$ 段 $A_j$ 是 $v_{j-1},v_j$ 间的任意有限零场铁磁圆周图。
* 每个 $v_j$ 可接一张只透过它和其它部分相通的任意图 $B_j$，允许只含 $v_j$。$p$ 的支撑在这些 $B_j$ 上，因而各 $A_j$ 的内部没有场标签。

则有绝对常数 $C$ 使
$$
   \boxed{\qquad
          H_n\le C n^4\Big(\sum_u p_u\Big)^{2n-2} H_1 .
           \qquad}                                                 \tag{1}
$$
尤其得到原判据 (A)。常数不读端点距离、度数或耦合上界。树上取唯一简单路作点列即满足条件。允许某些边强为零，可先用正强度证明再取极限。没有作用的孤立分量可以并入任一 $B_j$。

## 单段的角差

令 $\delta\in[-\pi,\pi]$ 是任意有限两端零场图两端的角差，取 $c=E\cos\delta$，$d=1-c$。则
$$
  E\delta^4\le C d^2,\qquad
  \operatorname{Var}(\cos\delta)\ge c_* d^2,\qquad
  E\sin^2\delta\ge c_* d .                                          \tag{2}
$$
这里 $c_*>0$ 为绝对常数。确实，用[两端极点分解](../inequality/ratio.md#条件均值的正极点分解)中未插入测试的部分，固定一端，另一端角密度可由
$$
              e^{h\cos\delta}\prod_l(1+b_l\cos\delta),
                       \qquad h\ge0,\quad 0\le b_l<1
$$
归一后一致逼近。此处固定的一端给出的恰是非负同轴场。取 $w=1-\cos\delta$，$\lambda=h+\sum_l b_l/(1+b_l)$。对每一逼近，把密度除以在零处的值，所得函数在 $[0,2]$ 至多为 $e^{-\lambda w}$，在 $[0,1]$ 至少为 $e^{-2\lambda w}$。又 $w\asymp\delta^2$，故归一常数与 $(1+\lambda)^{-1/2}$ 可比，且四阶角矩至多 $C(1+\lambda)^{-2}$。在 $w\in[1/8,1/4]/(1+\lambda)$ 与 $w\in[1/2,3/4]/(1+\lambda)$ 两段各有固定正质量。得 $d\asymp(1+\lambda)^{-1}$ 和两个下界。取极限证 (2)。此外 $c\ge0,\ E\cos2\delta\ge0$ 由角 Fourier 展开。

## 任意整数频率

取独立的上述 $\delta_j$，$c_j,d_j$ 逐段定义。对整数 $|k_j|\le n$，有
$$
 \left|\operatorname{Cov}\left(
    \cos\sum_j\delta_j,\ \cos\sum_j k_j\delta_j\right)\right|
              \le C n^2\operatorname{Var}\left(\cos\sum_j\delta_j\right).
                                                                    \tag{3}
$$
若 $\sum d_j\ge1$ 或某 $c_j\le1/2$，由
$$
   \operatorname{Var}\left(\cos\sum\delta_j\right)
      =\tfrac12(1+\prod E\cos2\delta_j)-(\prod c_j)^2
$$
知方差有绝对正底，结论成立。余下情形 $\prod c_j\ge e^{-2}$。把 $\cos\sum\delta_j$ 在各点的常数、$\cos\delta_j-c_j$ 和 $\sin\delta_j$ 的张积中展开，因对称性三者正交。保留一个中心化余弦的项及两枚正弦的项，(2) 给
$$
    \operatorname{Var}\left(\cos\sum\delta_j\right)
               \ge c_*'\left(\sum d_j\right)^2 .
$$
另一方面独立、对称及 (2) 给
$$
     E\left(1-\cos\sum k_j\delta_j\right)^2
       \le \tfrac14 E\left(\sum k_j\delta_j\right)^4
       \le C n^4 \left(\sum d_j\right)^2 .
$$
于是 Cauchy 得 (3)。

## 旁支的净荷

在单独一张 $B$ 上取接点 $v$，一列带号标签 $\epsilon_i=\pm1$ 在 $u_i$，记 $b=\sum_i\epsilon_i$。在 $\theta_v=0$ 时相应字符的均值 $a$ 在 $[0,1]$。若 $b\ne0$，则
$$
                      a\le\sum_i G_B(v,u_i),\qquad
            G_B(v,u)=E_B\cos(\theta_v-\theta_u).                    \tag{4}
$$
确实用共同转角，在 $v$ 添入 $|b|$ 枚反号标签，全图自由。任选其中一枚，按圆周实配对展开，$z=e^{\mathrm i\theta}=x+\mathrm i y$ 的颜色向量与同号向量双线性收缩为零，与异号向量收缩为二。因此指定的一枚必沿一条路接到原标签中的某个异号端。删掉该路后，在每点若路用了 $r$ 对，余图再用 $d$ 对时的额外分母比为
$$
                   (1)_d/(1+r)_d .
$$
这正是该点另把长度平方乘独立 $\operatorname{Beta}(1,r)$ 的 $d$ 阶矩，$r=0$ 时乘一。与[两端星的删路](../turn/ladder.md#对端点星)相同，余图上的其余插入连同削弱后的实际长度模至多一，故未归一余图矩至多为同一次削弱的配分。逐路求和就是所选两端的未归一普通二点，再对终点求和即得 (4)。重复标号照常按编号处理。

## 按第一及最后一处净荷选两端

给全图 $2n$ 个标签，位置为 $u_i$，其中 $n$ 正、$n$ 负。令 $\Phi=\sum_i\epsilon_i\theta_{u_i}$，令 $b_j$ 是 $B_j$ 上标签的净荷，$a_j$ 是该支在接点转到零后的字符均值。原图各段的角差 $\delta_j=\theta_{v_j}-\theta_{v_{j-1}}$ 独立，旁支转到接点为零后彼此独立且独立于各段。此由每段固定左端时配分与该端方向无关，沿点列逐段积分得到。故
$$
 \operatorname{Cov}(T,\cos\Phi)
   =\left(\prod_j a_j\right)
      \operatorname{Cov}\left(\cos\sum_{j=1}^L\delta_j,\
                    \cos\sum_{j=1}^L k_j\delta_j\right),
              \qquad k_j=\sum_{l\ge j} b_l .
$$
若 $b_j$ 全零则此式为零。否则令 $a<b$ 是第一、最后的非零净荷位置。$|k_j|\le n$，且在 $a<j\le b$ 以外全为零。故可先提出区间外的 $\prod c_j$，对区间内用 (3)。在旁支 $a,b$ 用 (4)，其余 $a_j\le1$。所得上界恰为
$$
           C n^2\!
           \sum_{u_i\in B_a,\ u_l\in B_b}
                   \operatorname{Cov}\big(T,\cos(\theta_{u_i}
                                                 -\theta_{u_l})\big).
$$
这是因为在单对标签上，区间内部给的正是 $\cos\sum_{a<j\le b}\delta_j$ 的方差，其余因子都相同。各对协方差非负，可扩大到一切不同标号对。

最后 $H_n$ 由旋转等于 $4^{-n}\binom{2n}{n}$ 乘 $|\sum p_u z_u|^{2n}$ 对试加 $T$ 键的导数。展开后使用上述逐词界，选择两个标号至多 $(2n)^2$ 种，其余位置各付 $\sum p_u$。而 $\sum_{u,v}p_up_v\operatorname{Cov}(T,\cos(\theta_u-\theta_v))=2H_1$，证得 (1)。
