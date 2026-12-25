# 树上同端普通桥的总时间是带类型的分枝过程

**研究推导，待复核。** 在树上可以把[实际时间普通桥](../traceaxis/active.md#普通链的绝对时间)的全部占用显式读出。以下只用有限树、零场铁磁 XY、单位半径、边强 $J>0$ 相同。公式用于[有序删圈的均匀端窗反例](leaf.md)。

## 记号

置 $\lambda=J/2$，
$$
   I_k(J)=\frac1{2\pi}\int_0^{2\pi} e^{J\cos\theta}\cos(k\theta)\,d\theta
         =\sum_{n\ge0}\frac{\lambda^{2n+k}}{n!(n+k)!},
           \qquad a_k(J)=I_k(J)/I_0(J).
$$
角度差在各边独立，故有 $C_k(x,y)=\langle z_x^k\bar z_y^k\rangle=a_k(J)^{d(x,y)}$，$d$ 为树距离。选定正整数 $k$，读 $k$ 条从 $x$ 至 $y$ 的指定配对普通桥，按共同半径扣量，只除一次真空配分。其质量是 $C_k(x,y)/k!$，因为 $k!$ 种配对等权。以下用 $\Pr_k$ 表将此测度除以自身质量。$T_i\in[0,1]$ 表该点所有桥的总实际时间。取任一顶点集 $E$，在 $E$ 上同时以剂量 $M$ 作[普通删圈](../traceaxis/active.md#时间衰减)，则
$$
   \frac{\mathbb E C_{k,M}(x,y)}{C_k(x,y)}
       =\mathbb E_k\exp\Big(-M\sum_{i\in E}T_i\Big)
       \ \xrightarrow[M\to\infty]{}\ \Pr_k\{T_i=0\ \forall i\in E\}.       \tag{1}
$$
在 $C_{k,M}$ 中，删圈后的实际半径也乘进端点标签。多次加势只将各点剂量相加。

## 时间的转移核

以 $x$ 为根，令 $\pi$ 是 $x$ 至 $y$ 的唯一路径，允许 $x=y$。给定每点父亲的时间，向下一代独立抽取各个孩子的时间。具体地，

* 根的时间有密度 $\pi_k(dt)=k t^{k-1}\,dt$ 于 $0<t<1$。
* 沿 $\pi$ 上的边，用下列从 $s$ 到 $t$ 的概率核，
$$
 P_k(s,dt)=
    \frac{\lambda^k}{I_k(J)}
    \left(\sum_{m\ge0}\frac{\lambda^{2m}s^m t^{k+m-1}}{m!(k+m-1)!}\right)
        I_0\!\big(J\sqrt{(1-s)(1-t)}\big)\,dt .                     \tag{2}
$$
* 其余每条边用同一个概率核
$$
 D(s,dt)=\frac{I_0\!\big(J\sqrt{(1-s)(1-t)}\big)}{I_0(J)}
       \left[\delta_0(dt)+\sum_{m\ge1}
               \frac{\lambda^{2m}s^m t^{m-1}}{m!(m-1)!}\,dt\right]. \tag{3}
$$
特别若父亲的时间为零，则 $\pi$ 以外的后代时间也全为零。

按级数和 Beta 积分直接验算各行总量。例 (2) 中令 $m+n=l$，对 $I_0$ 项取次数 $n$，积分后除去公共的 $\lambda^k/I_k$ 有
$$
       \sum_{l\ge0}\frac{\lambda^{2l}}{(l+k)!}
                  \sum_{m+n=l}\frac{s^m(1-s)^n}{m!n!}
               = I_k(J)/\lambda^k .
$$
在 (3) 中取 $k=0$ 的形式，$m=0$ 的项来自原点原子。还有两个性质，
$$
             \pi_k(ds)P_k(s,dt)=\pi_k(dt)P_k(t,ds),\qquad
             \int t\,D(s,dt)=a_2(J)s.                              \tag{4}
$$
第一式由对称性，第二式在上面的积分中再乘 $t$，对 $m\ge1$ 的积分变成 $\sum_{l\ge1}\lambda^{2l}s/[(l-1)!(l+1)!]$ 除以 $I_0(J)$。

## 从裸路径确定联合律

在[实际时间密度](../traceaxis/active.md#普通链的绝对时间)中暂去掉配分比和时间上界，称为裸测度。一般顶点的 Laplace 参数记作 $b_i$。取 $b_i$ 全部充分大，按停留积分和步数求和，$k$ 条裸路总时间表的 Laplace 变换为
$$
     [(A^{-1})_{xy}]^k,\qquad
      A_{ii}=b_i,\quad A_{ij}=-\lambda\mathbf1_{\{i\sim j\}}
                                                \quad(i\ne j).
$$
由树的逐叶消元，写 $r_i=b_i-\sum_{j\text{ 为 }i\text{ 的孩子}}\lambda^2/r_j$，则
$$
      [(A^{-1})_{xy}]^k
                =\lambda^{k d(x,y)}\prod_{i\in\pi}r_i^{-k}.
$$
确实对 $A u=e_x$ 从叶向根解得 $r_i u_i=\lambda u_{\rm parent}$（非根）及 $r_x u_x=1$。

从根向下依次反演。因 $r_i^{-k}$ 对应 $s^{k-1}ds/(k-1)!$ 乘以各子点的 $\exp(\lambda^2s/r_j)$，根先给出这份幂密度。若孩子 $j$ 沿 $\pi$，则 $r_j^{-k}\exp(\lambda^2s/r_j)$ 恰给出 (2) 中括号内的幂级数密度。若孩子不沿 $\pi$，只有指数，就给出 (3) 中方括号内的测度。后代指数依此递推。也可对结果直接求变换，所有项非负，Laplace 变换唯一性确定裸测度。

最后把 $T_i$ 限制在 $[0,1]$，乘回余图与初图的配分比。在树上此比恰为每条边乘上一份 $I_0(J\sqrt{(1-s)(1-t)})/I_0(J)$。因此得到 (2)、(3) 的联合律乘 $a_k(J)^{d(x,y)}/k!$。这给出所称的 $\Pr_k$。
