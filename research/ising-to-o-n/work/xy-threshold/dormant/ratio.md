# 零场记录图上的远端比值与误差平方和

用[整片观测](observation.md)和[端点因子化](factor.md)的温区及通道。允许预先指定任意一组普通边记录 $\mathcal H$，包括只读若干近端边、给出整份记录，或一条都不读。写
$$
 c_\omega(k)=\mathbb E[e^{\mathrm i k\cdot\theta}\mid\mathcal H],
 \qquad F_\omega(x,y)=c_\omega(x-y).
$$
$k$ 为零和整数表，点名兼作单位荷。任取总荷为一的固定有限模板 $P$，选一个固定锚点 $x$，记
$$
              r^\omega_{P,x}(y)=c_\omega(P-y)/F_\omega(x,y).
$$
有限记录可在改图上计算，全部可数记录的等式与不等式逐个读数从条件期望鞅取极限。由原近邻边的统一正下界和[有限移荷](../../embedding/energy.md#有界电荷的局部换位)，上述比值有严格正的上下界，与 $\mathcal H$ 及 $y$ 无关。以下推导待复核。

## 结论

存在 $\mathcal H$ 可测的 $r^\omega_{P,x}(\infty)$，对任意 $\delta>0$，
$$
  \boxed{\quad
  \int_a^b\mathbb E_\mu
     |r^\omega_{P,x}(y)-r^\omega_{P,x}(\infty)|^2\,d\beta
             \le C_{P,x,\delta}\,(1+|x-y|_\infty)^{-1+\delta}.
  \quad}                                                             \tag{1}
$$
常数对 $\mathcal H$ 一致。具体地，
$$
 \int_a^b\mathbb E_\mu
     \sum_{y\in Q_R(x)}
          |c_\omega(P-y)-r^\omega_{P,x}(\infty)F_\omega(x,y)|^2\,
                               d\beta \le C_{P,x,\delta}R^\delta .     \tag{2}
$$
无记录时极限由[指定温度比值](../separation.md)识别，(2) 在齐次图上可用[磁窗加权方差](../rank.md#平方可和误差)加强为几乎处处可和。此处的 (1) 直接在**同一零场**的图上比较远端，特别不要求观测图有空间反射正性。

在读取全格记录时，若 $P$ 是一个点 $w$，有
$$
     r^\omega_{w,x}(\infty)=L_w/L_x
                               \quad(d\beta\,d\mu\text{ 几乎处处}),  \tag{3}
$$
$L$ 为[单源密度](equivalence.md)。所以归一化到邻点的比值有 (1) 中的幂次控制，即使归一化到原齐次二点时[已证的一阶绝对矩误差](factor.md#结论)只按对数衰减。

## 三点空间平滑

对任一原近邻键 $e$，在未给出记录的齐次零场态记
$$
                  B_\beta(e;y,z)=\operatorname{Cov}(C_e,C_{y-z}).
$$
设 $|y-x|_\infty\in[R,4R]$，$e$ 在 $Q_{R/10}(x)$ 里。则对充分大的 $R$，
$$
   \boxed{\quad
     \int_a^b \sum_{z\in Q_{R/10}(x)}
                B_\beta(e;y,z)\,d\beta\le C_\delta R^{-1+\delta}.
   \quad}                                                           \tag{4}
$$
先对任意 $z-y$ 固定，平移两点，把对同时平移的求和换成对 $e$ 的所有同向平移求和。由温度微分和非负性，
$$
 \int_a^b
  \sum_{|w-y|_\infty\le R/10}\ \sum_{z\in Q_{R/10}(x)}
        B_\beta(e;w,z)\,d\beta
                 \le\sum_{u\in Q_{6R}}G_b(u)\le C R^2 .
$$
第一步只需在有限自由图上保留任意有限组边的导数，再取极限。

现在把 $w$ 作为唯一移动点。写 $C_{w-z}=X_wX_z+Y_wY_z$，将 $X_z$ 或 $Y_z$ 和 $C_e-\langle C_e\rangle$ 放在反射面同一侧。由[高阶反射差分](pin.md#齐次图上的尖点场预算)，可取三根整格基，在 $y$ 的 $o(R)$ 邻域沿任一基的 $k$ 阶差分至多 $C_kR^{-k}$。另一侧的联合测试虽含 $z$ 与 $e$，仍一致有界，且沿每个法向均能留出长度至少 $cR$ 的转移。取 $0<\delta<1$，$n=\lfloor R^{1-\delta/3}\rfloor$，在三根基上依次用前 $k-1$ 个正阶矩均为零的有符号权作长度 $n$ 的平均，权绝对值至多 $C_k/n$。原值与平均的误差为 $C_k(n/R)^k$，用离散 Taylor 即得。先前双和中各项非负，故 (4) 左侧至多
$$
              C_k n^{-3} R^2 + C_k R^3(n/R)^k .
$$
取 $k\ge 12/\delta$ 即可。

## 移到观测图

对任何已读记录集 $\mathcal H$，
$$
    0\le\mathbb E_\mu\operatorname{Cov}_\omega(C_e,C_{y-z})
                     \le B_\beta(e;y,z).                            \tag{5}
$$
条件协方差的平均是原协方差减去两份条件均值的协方差。两份条件均值关于记录都递增，由[记录正关联](observation.md#截停的径向观测)得后者非负。对无限集沿有限穷竭即可。

先取两个固定一荷 $P,P'$ 之差为 $e$ 的有向单位荷。由[任意荷行列式 (3)](../rank.md)和[同号配对](../../switch/identity.md)，
$$
 \begin{aligned}
 &F_\omega(x,y) F_\omega(x,z)
   \left|\frac{c_\omega(P-y)}{c_\omega(P'-y)}
             -\frac{c_\omega(P-z)}{c_\omega(P'-z)}\right|^2\\
 &\hspace{40mm}\le
      C_{P,P',x}\operatorname{Cov}_\omega(C_e,C_{y-z}).
 \end{aligned}                                                       \tag{6}
$$
确实，两分母分别与 $F_\omega(x,y),F_\omega(x,z)$ 双向可比，行列式右端的 $c_\omega(P+P'-y-z)$ 可先沿固定边组移荷到 $2x-y-z$，再用两份普通二点作上界。若 $P,P'$ 都是邻点且 $x$ 取其一，常数是绝对的温带常数。

用[倒数和](../../infrared/inverse.md#结论)及删旁路下界，在 (4) 的范围内 (6) 左端的两个 $F_\omega$ 都至少为 $cR^{-3/2}$。对 $z$ 在 $Q_{R/10}(x)$ 作普通算术平均，再用 (4)、(5)，得到上面比值在 $y$ 与 $z$ 间的平均平方差，经温度、记录积分后至多 $C R^{-1+\delta}$。对一般模板，沿有限条近邻荷变换从 $x$ 到 $P$。各比值有统一上下界，乘积之差用有限个相邻比值之差控制即可。故对 $y,y'$ 同处 $[R,4R]$ 距离区间，通过共同的 $z$ 平均得到
$$
 \int_a^b\mathbb E_\mu
      |r^\omega_{P,x}(y)-r^\omega_{P,x}(y')|^2\,d\beta
                               \le C_{P,x,\delta} R^{-1+\delta}.      \tag{7}
$$
沿二进半径在二阶范数下求和，按几何级数收敛，再用 (7) 比到任意远点，证明 (1)。乘上 $F_\omega(x,y)^2\le C R^{-2}$ 逐壳求和得到 (2)。

## 单点的识别

现在给出全部记录。由[端点因子化](factor.md#结论)，$F_\omega(x,y)/G_\beta(x-y)-L_x L_y$ 在温度与记录的联合概率下趋零。由于 $L_x,L_y$ 严格正，且 $L_y$ 的分布只随 $\beta$ 而不随位置变化，$\Pr(L_x L_y<u)$ 在 $u\downarrow0$ 时对位置一致趋零。对 $w$ 用同一结论，原图的固定平移比趋一，因此
$$
                 F_\omega(w,y)/F_\omega(x,y)
                        \longrightarrow L_w/L_x
$$
于同一联合概率。和 (1) 比较得到 (3)。这是内部的一荷比值估计，不主张在同一满测集上对所有方向和所有远距位置同时逐点收敛。
