# 两个任意端点以外的同时降键

研究推导，待复核。三维零场最近邻 XY，取自由立方盒极限。假设 $\beta_\chi<\beta_c$，在开温带中取紧区间 $[a,b]$，向两边略放宽仍在带内。记 $G_t$ 为齐次点积，$G^J$ 为边强度 $J$ 的点积。取[普通严格幂](../xy/endpoint.md#结论) $1<p<3/2$。键 $e$ 到 $x$ 的距离 $d_x(e)$ 为其两端到 $x$ 的较小最大范数距离加一。写 $d_e=\min(d_x(e),d_y(e))$。

## 结论

几乎每个 $\beta\in[a,b]$ 上，同时对任意 $x,y$ 和 $0\le J_e\le\beta$，若 $v_e=\beta-J_e$ 在 $d_e<r$ 时为零，则有下述两条。

* 若 $0\le v_e\le A d_e^{-\alpha}$，其中 $\alpha>0$，则
$$
        1-\frac{G^J(x,y)}{G_\beta(x-y)}
               \le C_{\beta,A,\alpha,\epsilon}\,r^{-\alpha/4+\epsilon}.
                                                                      \tag{1}
$$

* 若 $1\le q<\infty$，$\rho<p$，各二进 $l\ge1$ 上 $\sum_{l\le d_e<2l}v_e^q\le A l^\rho$，则
$$
        1-\frac{G^J(x,y)}{G_\beta(x-y)}
              \le C_{\beta,A,q,\rho,\epsilon}
                     r^{-(p-\rho)/(4q-3)+\epsilon}.                  \tag{2}
$$

$\epsilon>0$ 任意。两式允许按样本选端点、降键和删键。特别适用于有界的任意有限 $q$ 次幂和。在 $q=2$ 且全局二次和有界时，[平方可和的导数控制](slope.md)给出更强的幂次，也允许升键。

证明沿用[单端径向包络](../../../ising-to-o-n/work/xy-threshold/dormant/envelope.md)的开迹中间壳测试。这里有两个补充。有限点对的距离可以落在相邻两次改图所用的尺度之间，须统一控制一整段齐次温差。两端同时改动时，靠近第一端的壳测试中，第二条腿本身也遇到一整组改动。

## 齐次点对的小温差

几乎每个 $\beta$ 上，对所有小 $h>0$、$R\ge2$ 同时有
$$
 \sup_{|z|\le R}
   \left(1-\frac{G_{\beta-h}(z)}{G_\beta(z)}\right)
       \le C_{\beta,\epsilon}\, h\log^{20}(2/h)
                                 \log^{3+\epsilon}(2R).              \tag{3}
$$
这里及下文 $|z|$ 为最大范数。先取 $h=2^{-j}$，$R=\exp K$，$K$ 走二进。记 $\Delta(z)=G_\beta(z)-G_{\beta-h}(z)\ge0$。对每个 $z$ 有
$$
     \int_a^b\log\frac{G_\beta(z)}{G_{\beta-h}(z)}\,d\beta
                                       \le C h\log(2+|z|),
$$
只须平移积分区间并用[齐次下界](../../../ising-to-o-n/work/infrared/inverse.md#结论)。

在二进壳 $M\le|z|\le2M$ 上先考虑 $M\le h^{-8}$。按[小温差的局部插值](exterior.md#任意方向上的小温差)，用次数 $C(j+1)$ 的多项式以 $h M^{-12}$ 的误差逼近 $\Delta$，得到
$$
     \sup\frac{\Delta(z)}{G_\beta(z)}
       \le\frac{C(j+1)^{12}}{M^3}
           \sum_{M/2\le|w|\le4M}\log\frac{G_\beta(w)}{G_{\beta-h}(w)}
                       + C h M^{-9}.
$$
这里用[分离解析图](../../../ising-to-o-n/work/ward/flux/chart.md#结论)截断，局部块宽为 $c M/\log^2(2M)$。若块宽小于次数平方的大常数倍，则右侧系数已足以直接保留中心一项。此式的温度积分在这些壳上相加至多 $C h(j+1)^{14}$。

在 $M>h^{-8}$ 时改用轴值 $g_t(n)=G_t(ne_1)$。由[定量旋转](../neutrality/rotation.md#结论)的 $q=0$ 估计和齐次下界，在 $t=\beta,\beta-h$ 时，均有
$$
                G_t(z)=g_t(\lfloor |z|_2\rfloor)(1+O(h)).
$$
这里取整的相对误差为 $O(M^{-1}\log(2M))$，因为轴向对数凸性和 $g_t(M)\ge cM^{-3/2}$ 给出 $|(\log g_t)'|\le C M^{-1}\log(2M)$ 于 $[M/4,8M]$。

对任意 $M\le n\le4M$，在复圆盘 $|w-n|\le c M/\log(2M)$ 内有
$$
       |g_t(w)|\le g_t(\Re w)\le Cg_t(n)\le Cg_\beta(n),
$$
第一步用正转移的谱表示。故在半径减半的实区间上，用次数 $C(j+1)$ 的多项式即可把 $g_\beta-g_{\beta-h}$ 逼近到误差 $h g_\beta(n)$。对整数上的非负差用[局部插值 (3)](../xy/direction.md#在多项式小的量级上插值)的一维证明，得
$$
    \sup_{M\le|z|\le2M}\frac{\Delta(z)}{G_\beta(z)}
         \le C h+\frac{C(j+1)^2\log(2M)}{M}
                    \sum_{M/2\le n\le8M}
                         \log\frac{g_\beta(n)}{g_{\beta-h}(n)} .
$$
右侧的积分在 $M\le R$ 上相加至多 $C h(j+1)^2 K^3$。合并两段，除以 $h(j+1)^{20}K^{3+\epsilon}$ 后对 $j,K$ 可和。由 Markov 和 Borel–Cantelli 即得 (3)，一般 $h,R$ 用单调性补齐。

## 单端测试在一段温差上的一致性

固定 $A,\alpha$，先取充分大的二进 $r$，置
$$
      r_0=r,\qquad r_{n+1}=\left\lceil\exp(r_n^{\alpha/4})\right\rceil,
      \quad s_n=2r_{n+1},\qquad \delta_n=A r_n^{-\alpha}.
$$
以 $t$ 为齐次背景，记 $J_n^x(t)$ 为在 $r\le d_x(e)<r_{n+1}$ 上减去 $A d_x(e)^{-\alpha}$ 的表，$J_{-1}^x(t)\equiv t$。取 $r$ 足够大，使下述比较中的所有边强度都在固定放宽区间内。

沿用[中间壳估计 (3)–(8)](../../../ising-to-o-n/work/xy-threshold/dormant/envelope.md#从中间壳向所有远端传递)，记
$$
 \begin{aligned}
  H_u&=Q_u\setminus Q_{\lfloor u/2\rfloor},\\
  D_{n,z}(\beta)&=\log\frac{G^{J_{n-1}^0(\beta)}(0,z)}
                              {G^{J_{n-1}^0(\beta-2\delta_n)}(0,z)},\\
  E_n(\beta)&=\frac{C}{\log s_n}\left[
          1+\sum_{\substack{u\text{ 为二进}\\s_n^8\le u\le s_n^{24}}}
                           u^{-3}\sum_{z\in H_u} D_{n,z}(\beta)\right].
 \end{aligned}                                                        \tag{4}
$$
则同时对 $\beta-\delta_{n+1}\le t\le\beta$ 有
$$
       \inf_{|w-x|\ge s_n^{60}}
          \frac{G^{J_n^x(t)}(x,w)}{G_t(w-x)}
                         \ge 1-\sum_{j=0}^n E_j(\beta).               \tag{5}
$$
事实上 $J_n^x(t)\ge J_{n-1}^x(\beta-2\delta_n)$。在 (4) 的全部壳上，对上一层在温度 $\beta$ 应用 (5)，因 $s_n^8/2\ge s_{n-1}^{60}$，再用 $1-e^{-d}\le d$ 得
$$
    \frac{G^{J_n^x(t)}(x,x+z)}{G_t(z)}
                \ge 1-\sum_{j<n} E_j(\beta)-D_{n,z}(\beta).           \tag{6}
$$
在 $n=0$ 时直接从恒等比值启动。按 $t,s_n$ 选取至少 $c\log s_n$ 个好壳，对每壳按 $G_t(z)/\sum_{H_u}G_t$ 平均，单点的权至多 $C u^{-3}$。由所引 (8)，非负壳比的权和至少一，归一后每壳权至多 $C/\log s_n$，所付总误差至多 $C/\log s_n$。将 $D_{n,z}\ge0$ 放大到全部候选壳，得到 (5)。所用估计在放宽区间上一致。

由平移温度积分区间，$\int_a^b D_{n,z}\le C\delta_n\log(2+|z|)$，故
$$
    \int_a^b\sum_{n\ge0} E_n
         \le C\sum_{n\ge0}\left((\log s_n)^{-1}
                                             +\delta_n\log s_n\right)
         \le C r^{-\alpha/4}.
$$
沿二进 $r$ 得几乎处处 $\sum_{n\ge0}E_n\le C_{\beta,\epsilon} r^{-\alpha/4+\epsilon}$。

## 两端同时保留

设 $R=|x-y|$。若 $R\le2s_0^{60}$，由齐次背景 $\beta-\delta_0$ 作下界，用 (3) 即得 (1)。否则取 $n$ 使 $2s_n^{60}<R\le2s_{n+1}^{60}$。取 $t=\beta-\delta_{n+1}$，由 (3) 有
$$
             G_t(y-x)/G_\beta(y-x)
                      \ge1-C_{\beta,\epsilon}r_{n+1}^{-\alpha/4+\epsilon}.
$$
此处可先将 (3) 中的 $\epsilon$ 取得更小。将 $J_n^x(t)$ 与 $J_n^y(t)$ 的两组降量同时加在 $t$ 上，所得表记为 $B$，两组支撑不交，且 $B\le J$。

记 $s=s_n$，对上述好壳中 $z\in H_u$，有
$$
 \begin{aligned}
    G^B(x,x+z)&\ge G^{J_n^x(t)}(x,x+z)-C s^3 R^{-2},\\
    G^B(x+z,y)&\ge G^{J_n^y(t)}(x+z,y)-C s^3u^{-1}G_t(y-x).
 \end{aligned}                                                        \tag{7}
$$
分别只沿另一组改键积分，用[普通两腿配对](../../../ising-to-o-n/work/infrared/sharpness/bubble.md#闭迹损耗)放大到齐次图。第一式中两腿都长于 $R/2$，第二式中短腿至少 $u/4$，长腿的齐次值至多 $C G_t(y-x)$。这里还用到[齐次平移比较](../xy/direction.md#在多项式小的量级上插值)，$G_t(y-x-z)/G_t(y-x)=1+O(s^{-6})$。因 $G_t(z)\ge c s^{-36}$，(7) 两个误差分别相对 $G_t(z),G_t(y-x)$ 均为 $O(s^{-5})$。

在 $B$ 图上对 $x\to y$ 用所引中间壳的开迹测度 $\mathcal M$，分母取 $G_t(y-x)$。其质量为 $G^B(x,y)/G_t(y-x)$。令 $I_z$ 为访问 $x+z$ 的指示，$V$ 为各好壳 $\sum_{z\in H_u}I_z/\sum_{H_u}G_t$ 的等权平均。由
$$
      \mathcal M(I_z)=G^B(x,x+z)G^B(x+z,y)/G_t(y-x)
$$
及 (6)、(7)，再对距离 $|y-x-z|\ge s^{60}$ 从第二端使用 (5)，得
$$
                  \mathcal M(V)\ge1-C\sum_{j\le n}E_j(\beta).
$$
二阶矩只需把[保留次序的二访上界](../../../ising-to-o-n/work/xy-threshold/separation.md#保留顺序的二访界)中所有点积放大到 $G_t$。这正是所引中间壳 (7) 取齐次图的情形，故 $\mathcal M(V^2)\le1+C/\log s$。所有这些比较可先在有限自由盒上对有限壳集进行，再送盒极限。于是从 $\mathcal M(1)\ge 2\mathcal M(V)-\mathcal M(V^2)$ 得到 (1)。

二进 $r$ 外取较小的相邻二进数。对正有理 $\alpha$ 及正整数 $A$ 取共同满测集即可，任意 $\alpha$ 从下逼近。

## 壳上幂和

对 $q=1$ 直接用[三点估计 (3)](triangle.md#对任意实际点对的稀薄删键)。对 $q>1$，取 $\alpha=4(p-\rho)/(4q-3)$。在 $v_e\le d_e^{-\alpha}$ 的部分先用 (1)，在余下的键逐条积分，两腿仍用齐次图上界。每个二进壳上余键的降量和至多 $C A l^{\rho+\alpha(q-1)}$。由三点估计，总附加误差至多
$$
        C A\sum_{l\ge r/2} l^{-p+\rho+\alpha(q-1)}\log^p(2l)
                           \le C' A r^{-\alpha/4}\log^p(2r).
$$
对无穷多条键可直接在任意有限自由盒上比较后取极限。这给 (2)。

此处的幂和条件还不能支付一个固定幅度的二维整层，也没有给出横向加键后混合二阶导数的下界。
