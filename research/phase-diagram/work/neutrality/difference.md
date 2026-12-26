# 空间差分与每一对格点附近的能量协方差

**研究推导，待复核。** 采用[定量旋转](rotation.md)的模型和轴向连续谱插值 $g$。先对任意有限 $N\ge2$ 讨论零场、$m_*=0$ 的偶周期立方盒极限。令 $G(x)$ 为自旋点积二点，$L=\log(2+R)$，$R=|x|_2\ge2$。

## 角误差的差分

对任意固定 $k\ge0$，$\nabla^k$ 为任意依次 $k$ 个坐标一步差分，正反向均可，充分大 $R$ 有
$$
     \boxed{\qquad
       \big|\nabla^k\big(G(x)-g(|x|_2)\big)\big|
                    \le C_k R^{-5/2-k} L^{7+k}.
     \qquad}                                                        \tag{1}
$$
以下给出一个可同时取各项普通偏导的局部版本。取最大坐标为正的第一坐标，其余情形用立方对称。仍按[定量旋转的联合谱](rotation.md#两个法向的解析表示)，在以 $x$ 为中心、半径 $c R$ 的复多圆盘内置
$$
      F(z)=\int e^{-E z_1+\mathrm i p z_2+\mathrm i p' z_3}\,d\mu,
      \qquad f(z)=g\big(\sqrt{z_1^2+z_2^2+z_3^2}\big).
$$
根取正实部分支。由 $E\ge c_0 |(p,p')|$，取 $c$ 足够小，两个函数的模均至多 $g(R/4)\le C/R$。在实格点 $F(z)=G(z)$。

在小固定比例的实立方体内，用多圆盘上的 Taylor 多项式 $P$ 逼近 $F-f$，总次数 $n=\lceil C_k' L\rceil$。按 Cauchy 系数界，函数及固定 $k$ 阶以内导数的逼近误差都可取到 $O_k(R^{-10-k})$。实立方体取整格端点。多项式在其中的格点上由[旋转误差 (1)](rotation.md#结论)至多 $C R^{-5/2}L^7$。在全实立方体中每个坐标方向的导数上确界至多 $C n^2/R$ 乘多项式的上确界，由 Markov 多项式不等式。因此在达到最大模的位置改取最近格点只损失 $O(n^2/R)$ 倍，得到同一量级的全立方体上界。再在内部固定较小比例的立方体依次用一维 Bernstein 多项式不等式，每次只付 $C_k n/R$，故
$$
       |\partial^k(F-f)|\le C_k R^{-5/2-k} L^{7+k}.
$$
在单位步长内积分即得 (1)。

## 对数的两个切向

再设 $\beta\in\mathcal D_N$。此时 $g(R)\ge c R^{-2}$。对每个固定 $k$，有
$$
     |g^{(k)}(R)|\le C_k g(R)(L/R)^k,\qquad
                    -g'(R)\ge c g(R)/R .                            \tag{2}
$$
首式把轴向谱分到 $E\le C'_k L/R$ 及其余部分，后者用总质量及指数衰减。末式用[轴向预测 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)的单点标量版本，取 $B$ 充分大使 $g(BR)\le g(R)/2$，由 $g$ 凸即得。该预测只需平移混合、空间的坐标与面对角反射正性，适用于这里的零磁化参考态。非整数半径用轴向不增性扩大 $B$。

由 (1) 的局部版本及 (2)，在 $x$ 的固定有界邻域上 $F$ 是实正值，并且
$$
   \partial^k(\log F-\log f)=O_k(R^{-1/2-k} L^{7+k}),
          \qquad \partial^k\log f=O_k((L/R)^k)\quad(k\ge1).
$$
确实 $f\ge cR^{-2}$，$f$ 的 $k$ 阶导数除以 $f$ 为 $O_k((L/R)^k)$，可先微分 $(F-f)/f$。特别 $\nabla_{\mathbb R^3}^2\log f(x)$ 在正交于 $x$ 的平面上等于 $g'(R)/(R g(R))$ 乘恒等，至多 $-c/R^2$。因而某一对坐标 $a,b$ 满足
$$
                |\partial_a\partial_b\log F(x)|\ge c'/R^2.
$$
这些坐标可相同。在 $x$ 的两格邻域内，该偏导变化为 $o(R^{-2})$，仍有同一符号。因此，取 $i,j$ 使 $x=j-i$，令 $i'=i+e_a,\ j'=j+e_b$，用 $G_{uv}=G(v-u)$，有
$$
   \boxed{\qquad
     |G_{ij}G_{i'j'}-G_{ij'}G_{i'j}|\ge c\,g(R)^2/R^2 .
   \qquad}                                                         \tag{3}
$$
这是对数交比的混合差分在单位正方形上的积分，再用四个因子各自与 $g(R)$ 同阶。到此不依赖 XY 特有的荷比较。

## XY 的两条实际键

下面限 $N=2$，$\beta_\chi\le\beta\le\beta_c$。以 $K(x)=\pi(e^{2\mathrm i(\theta_i-\theta_j)})$ 记二荷二点。取 (3) 选出的 $e=ii', f=jj'$，则
$$
  \boxed{\qquad
      \operatorname{Cov}_\pi(C_e,C_f)\ge c\,\Omega(e,f)
             \ge c'\,\frac{g(R)^4}{R^4 K(x)}
             \ge c''\,\frac{g(R)^2}{R^4}.
  \qquad}                                                          \tag{4}
$$
这里 $\Omega$ 为[同时删两键的对数配分超额](transfer.md)。第一步用该文中两键协方差乘配分比平方后的非负系数，右侧双重积分由原耦合处的读数控制。

给出行列式在同时删键后的版本。沿用[重数平方](transfer.md#从参考角流读出下界)的 $w_n,I_n$，先在有限自由盒令 $p=i+i'-j-j'$，以点表示单位荷。由[双副本行列式](../../../ising-to-o-n/work/infrared/sharpness/charge.md#有限图的行列式界)的同奇偶计算，
$$
     G_{ij}G_{i'j'}-G_{ij'}G_{i'j}
              =\frac{2}{Z^2}\sum_n w_n I_n(S_e S_f) I_n(\cos(p\cdot\theta)).
$$
事实上 $2S_eS_f=\cos((e-f)\cdot\theta)-\cos((e+f)\cdot\theta)$，分别与 $p$ 作半和半差即可。用 Cauchy 将分母 $(1+n_e)(1+n_f)$ 放在第一个平方，得到 $C\Omega$ 的上界。第二个平方则有
$$
    \frac{1}{Z^2}\sum_n w_n (1+n_e)(1+n_f)
                 I_n(\cos(p\cdot\theta))^2
                     \le C\Phi(p)\le C' K(x).
$$
只需将两边耦合加倍，再用[有界移荷](../../../ising-to-o-n/work/ising-ii/remote.md#有界电荷的移点比值)控制 $\Phi(p)$ 的改变量，并将 $i',j'$ 的荷各自移回 $i,j$。有限体积后送自由盒极限，采用 (3)，即得中间一步。最后 $K(x)\le 2G(x)^2$ 用[复 Wick 比较](../../../ising-to-o-n/work/sector/matching.md)即可。

## 任意临界外角

记 $A_i=V(S_i)$ 为[整星删去代价](star.md)。对充分大 $R=|i-j|_2$，由[两键传递 (1)](transfer.md)及 (4) 立即得到较[两次近轴传递](power.md)更强的所有方向结论
$$
   \boxed{\qquad
       A_i\ge c\,\frac{g(R)^4}{R^4 K(j-i)} A_j
                   \ge c'\,\frac{g(R)^2}{R^4} A_j
                   \ge c'' R^{-8} A_j .
   \qquad}                                                         \tag{5}
$$
这里没有 $\epsilon$ 次幂损失。小距离用[相邻星比较](star.md#从整星回到一条键)即可。若 $\beta_\chi<\beta\le\beta_c$，则 $R^7 A_i/A_j$ 在 $A_j>0$ 时沿所有方向一致趋于无穷，由[轴向倒数和 (1)](../../../ising-to-o-n/work/infrared/inverse.md#结论)即得。后一个结论不能在 $\beta=\beta_\chi$ 时直接使用。

若 $\eta\ne\pi$，固定 $j$，就有 $A_j>0$。由[标记比较 (1)](marked.md)，(5) 的全部下界也适用于任意以 $i$ 为非零电荷点的中性模长相对亏量。因而只要某一列标记点 $i$ 上能找到相对亏量为 $o((1+|i|)^{-8})$ 的荷，就可推出任意给定的态等于 $\pi$。这里还未证这种荷的存在。
