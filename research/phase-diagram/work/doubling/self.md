# 用横向自环在任意分量下保留标量响应

研究推导，待复核。沿用[真实正场的补偿式 (4)](balance.md#真实温度和环境变化)。对任意固定 $N\ge3$ 和正紧逆温区间，可在原横向图中多读一份**每点一个整数**的记录，使每份环境中的标量响应至少保留原来的一半，不再需要 $\lambda\le B_N$。下文还允许任意预先指定且小于一的保留比例。剩余的环境项仍须控制。

## 一维先验的统一界

取 $D\ge3$，单点先验为
$$
             d\mu_{D,c}(x)=\mathrm{const}\cdot
                  (1-x^2)^{(D-3)/2}e^{c x^2}\,dx,\qquad |x|\le1.
$$
任给 $\Lambda>0$，存在 $c_*(\Lambda)<\infty$，使下列结论在 $c\ge c_*(\Lambda)$ 时对全部 $D\ge3$ 一致成立。可在标量铁磁图逐点使用不同的 $D$ 与 $c$。令 $F$ 为任意坐标单项式，$L_i$ 是只在点 $i$ 将变量乘 $e^{s/2}$ 时 $F$ 的期望在 $s=0$ 的导数。伸缩同时用于单项式、边作用和非负场，未改先验。则
$$
           \boxed{\qquad L_i\ge\Lambda
                       \operatorname{Cov}(F,x_i^2)\ge0 .\qquad}     \tag{1}
$$
常数不读图、场或耦合大小。

按[双副本奇次矩](../resample/moment.md#化为双副本奇次矩)，在一个点上取两份独立先验 $x,y$，只需证明对所有 $m,n\ge0$，
$$
    \left.\partial_s\mathbb E\left[
       e^{-s\Lambda x^2}
       (e^{s/2}x+y)^{2m+1}(e^{s/2}x-y)^{2n+1}
                                \right]\right|_{s=0}\ge0 .
$$
这是将先验微分项 $-\Lambda x^2$ 和缩放一起应用在第一份。先验归一导数乘零，因零处奇次矩反对称。把两个符号平均，置 $u=x^2,v=y^2,r=\min(m,n),k=|m-n|$，得到核
$$
 K=(u-v)^{2r+1}P_k,\qquad
 P_k=\tfrac12\left[(\sqrt u+\sqrt v)^{2k}
                          +(\sqrt u-\sqrt v)^{2k}\right].
$$
$P_k$ 是对称多项式且有非负系数。所需导数由交换两份等于
$$
          \tfrac12\mathbb E\left[(u\partial_u-v\partial_v)K
                                                   -\Lambda(u-v)K\right].
$$
在 $u>v>0$，对 $k\ge1$，
$$
    (u\partial_u-v\partial_v)\log P_k
           \ \ge\ k\frac{\sqrt u-\sqrt v}{\sqrt u+\sqrt v}
                          \ \ge\ \tfrac k4(u-v).
$$
这是对两个正幂分别取对数导数，再按它们在和中的份额平均。故在 $k\ge4\Lambda$ 或 $2r+1\ge\Lambda$ 时，所需导数的被积函数已经非负，用 $(u-v)^2\le u+v$ 即可。

只余有限多个 $r,k$。将 $(u,v)$ 的律乘上 $(u-v)^{2r}(u+v)P_k$ 再归一。该权下
$$
          \mathbb E_{\rm wt}\frac{(u-v)^2}{u+v}\longrightarrow0
           \qquad(c\to\infty)
$$
对 $D$ 一致。商在原点定义为零。确实取任意 $c\to\infty$ 的序列，设 $a=(D-3)/2$，取子列使 $c/(a+c)\to z\in[0,1]$。单变量指数除以 $a+c$ 后的极限是 $z u+(1-z)\log(1-u)$，$z=1$ 时取 $u$。它在 $[0,1]$ 上有唯一最大点 $u_*$。在 $(u_*,u_*)$ 的任意邻域以外，两点指数之和与极大值有严格间距，对充分大的子列指标仍成立。对边界一点趋一的情形直接用对数项非正，当 $z<1$ 时该项趋于负无穷。另一方面，在邻域内可取两坐标互异的内部小矩形，使上述间距缩小一半，且多项式权和 $(uv)^{-1/2}$ 的乘积在此有正下界。这就给出所称集中性。故 $(2r+1)(u+v)$ 这一项已足以支付 $\Lambda(u-v)^2$ 的平均，证明 (1)。

## 不改变原图

在每个格点把指数加上恒等常数
$$
                         c X_i^2+c(1-X_i^2)=c .
$$
按[横向配对环境](balance.md#一份固定环境上的响应)展开横向边，保持 $cX_i^2$ 在标量先验内，将第二项也作指数级数。于是增加的整数 $w_i$ 在给定 $X$ 及原环境后独立，服从参数 $c(1-X_i^2)$ 的 Poisson 律。给定新记录 $(v,w)$，标量先验正是
$$
                    \mu_{N+2v_i+2w_i,c}.
$$
这没有改变场或温度。也没有让 $c$ 随体积或外场发散。

取 $0<\epsilon<1$，在所选逆温区间上端 $\beta_+$ 置
$$
       \Lambda=(1+3\beta_+)/(1-\epsilon),\qquad c\ge c_*(\Lambda).
$$
沿用[同号两荷在实场下的上界 (6)](charge.md#实场中的同号荷)，有 $\lambda\le(1-\epsilon)\Lambda$。用 (1) 代替原先的单点比较，重复[固定环境上的微分](balance.md#一份固定环境上的响应)，得到
$$
               L_{v,w}(h)\ge \epsilon h M_{v,w}(h)/2 .
$$
因而对真实正场压强增量有
$$
  \boxed{\quad
      \frac{\beta}{N}\partial_\beta P\ \ge\
          -\frac{1-\epsilon}{2}hM+
          (\nu_h^c-\nu_0^c)J_c,\qquad
           J_c(v,w)=V^{-1}\langle Q_X\rangle_{v,w,0}.
       \quad}                                                        \tag{2}
$$
$\nu_h^c,\nu_0^c$ 是真实场下新的整数记录律。原来的压强和 $Q_X$ 都未改。式 (2) 让[重入负部的必要条件 (6)](balance.md#真实温度和环境变化)延伸到所有固定 $N\ge3$，其中只须把环境差换成此处的差。这里仍然只取一个固定的 $c$。增大 $c$ 时，记录越来越能读出 $X_i^2$，没有证明环境负部同时减小。
