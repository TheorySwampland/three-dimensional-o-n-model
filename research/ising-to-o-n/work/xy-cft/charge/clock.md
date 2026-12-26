# 时间分离截去同缝流的短程对数

**格点推导，待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的无源整数流 $I$。记
$$
       Q_t(f)=\sum_x f(x/R) I_{(t,x),(t+1,x)},\qquad
       V(f,g)=\int_{\mathbb R^2}\nabla f\cdot\nabla g ,
       \qquad C_R(d;f,g)=\mathbb E Q_0(f) Q_d(g)
$$
其中 $R=2^n$，$x\in\mathbb Z^2$，$f,g$ 为实光滑紧支测试。沿用[同缝正性](../../ward/trace.md#同缝的正性)，置
$$
 U_d(z)=-K_{00}(d,z),\qquad
 M_r=\tfrac14\sum_{0<|z|_\infty\le r}|z|_2^2 U_0(z),
 \qquad a_j=M_{2^j}-M_{2^{j-1}}\quad(j\ge0).
$$
$K$ 为整数流协方差，$M_r=0$ 于 $r<1$。$U_0(z)\ge0$ 于 $z\ne0$，而 $d>0$ 时不要求 $U_d$ 有同号。

## 无条件余项

对于 $0\le d\le R$ 取 $k=\lfloor\log_2\max(1,d)\rfloor$，有
$$
 \boxed{\quad
  |C_R(d;f,g)-(M_R-M_d)V(f,g)|
       \le C_{f,g}\,(H_{k,n}+H_{n,n}),\qquad
  H_{k,n}=1+\sum_{j=0}^n 2^{-|j-k|}a_j+\sum_{j>n}4^{n-j}a_j .
 \quad}                                                              \tag{1}
$$
若 $d\ge R$，可在主项和误差中都把 $d$ 换成 $R$。若 $d$ 有界，则第一项 $H_{k,n}$ 可直接换为 $O(1+d)$。

先证法向、切向点值的壳控制。令
$$
 u_j=2^{4j}U_0(2^j e_1),\qquad
 N(t)=K_{00}(t,0),\qquad p_j=2^{4j}N(2^j).
$$
均有
$$
 u_j+p_j\le C\left(2^{-3j}+\sum_{s=0}^{j+1}2^{-3(j-s)}a_s\right).
                                                                        \tag{2}
$$
事实上，给定充分小的固定 $\epsilon>0$。若 $u_j>\epsilon u_{j-1}$，则 $U_0(2^{j-1}e_1)\le(16/\epsilon)U_0(2^j e_1)$。[横轴附近的下界](../../ward/trace.md#每个好壳的贡献)的证明给半径 $c_\epsilon 2^j$ 邻域内均有至少轴上半值，故 $u_j\le C_\epsilon(a_j+a_{j+1})$。合并另一情形得 $u_j\le\epsilon u_{j-1}+C_\epsilon(a_j+a_{j+1})$。由[面对角反射 (4)](../../ward/trace.md#横轴的正下密度)，$p_j\le 256\sqrt{p_{j-2}u_{j-2}}\le\epsilon p_{j-2}+C_\epsilon u_{j-2}$。取 $\epsilon<2^{-10}$ 迭代即得 (2)，有限个初值由常数吸收。

由整行和为零及切向对称性，
$$
 C_R(d;f,f)=\tfrac12\sum_z U_d(z)
                 \sum_x[f((x+z)/R)-f(x/R)]^2 .
$$
$d=0$ 用[同缝 Taylor 展开 (4)](central.md#去掉少量尺度)，在 $j>n$ 的尾项保留 $4^{n-j}$ 即得。以下 $1\le d\le R$。法向反射给 $|U_d(z)|\le N(d)$，故 $|z|_\infty\le d$ 部分总量至多 $C_f d^4 N(d)\le C_f p_k$。若 $t=|z|_\infty>d$，则
$$
      |U_d(z)-U_0(z)|
          \le C(d/t)U_0(\lfloor t/2\rfloor e_1).                      \tag{3}
$$
沿最大切向坐标读转移，在两端各留约 $t/4$ 的间距。余下空带上移位 $d$ 所得算子差至多 $Cd/t$，由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)逐步位移即可。两端反射范数乘积由轴上相关控制，可向上取整两端留距，有限小 $t$ 调整常数。

于是远部将 $U_d$ 换成 $U_0$ 所付至多
$$
 C_f\sum_{j\ge k}2^{k-j}\min(1,4^{n-j})u_{\max(0,j-1)}
       \le C'_f H_{k,n},
$$
其中远部按 $2^j\le t<2^{j+1}$ 分组，末步用 (2) 及几何和。对 $d<|z|_\infty\le R$ 的 $U_0$ 作同一 Taylor 展开，误差至多 $C_f H_{n,n}$，余尾同阶，得到 (1)。$d$ 有界时也可用[相邻缝守恒](../../ward/trace.md#预测与相邻接缝)及 $M_d=O(1+d)$。$d\ge R$ 时由法向正转移，$0\le C_R(d;f,f)\le C_R(R;f,f)$，见[有隙缝流](../../ward/current-bound.md#缝流的有隙范数)。极化给一般 $f,g$。

## 多个可同时使用的距离

以下称一次选取为**可用**，若满足下列任一情形。

* [标准柱曲率有界](central.md)时，$n$ 及所用的各个趋于无穷的 $k=\lfloor\log_2\min(d,R)\rfloor$ 均取自该文的密度一集合。此时 $b_k=\lfloor\sqrt k\rfloor$。若同缝有四次上界，可取全体指数。
* [前缀上界 (1)](prefix.md)时，$n\in[N/2,N-4b_N]$，所有趋于无穷的 $k$ 都至少为某固定 $\eta N>0$。使用该文 $b_k$，在 $k$ 及 $n$ 处均要求 $M_{2^{k+2b_k}}/M_{2^{k-3b_k}}\to1$，$n$ 处同理。

第一种情形允许另用有界 $d$，第二种也允许。对固定有限多个 $\alpha\in(0,1]$，同时取 $k=\lfloor\alpha n\rfloor$ 时，第一种情形仅删去自然密度零的 $n$，第二种只须在所选 $[N/2,N]$ 中删去 $o(N)$ 个 $n$。确实这些映射有一致有界重数，前缀的筛选只须把[对数比求和](prefix.md#去掉的尺度)的下端换成 $\eta N$。每个已选的距离可乘任意固定区间 $[c,C]\subset(0,\infty)$ 中的因子并取整，仍用原来的 $k$ 和 $b_k$ 作误差估计。

写 $\rho_R(d)=M_{\min(d,R)}/M_R$。在可用距离上有
$$
  C_R(d;f,g)/M_R=(1-\rho_R(d))V(f,g)+o(1),\qquad
          \rho_R(cd)-\rho_R(d)=o(1)                                   \tag{4}
$$
对正的固定倍数 $c$ 成立。事实上 $H_{n,n}=o(M_R)$；第一种情形在 $k$ 处用 $H_{k,n}\le 1+D_k=o(M_{2^k})$，$D_k$ 为[同缝误差](central.md#去掉少量尺度)。第二种情形在 $k$ 附近用对数比，在其外至前缀末端用指数权乘 $\Theta(N)$，更远用[前缀尾 (3)](prefix.md#前缀内估计)。有界距离直接用守恒。尚未证明 $\rho_R(\lfloor R^\alpha\rfloor)$ 一般收敛到 $\alpha$，也未在以上推导中假设正则变差。
