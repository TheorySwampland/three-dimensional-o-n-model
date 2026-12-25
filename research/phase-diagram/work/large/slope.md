# 小窗口内附加耦合引起的误差变化

研究推导，待复核。取[远端比较](compare.md)和[未展宽的两端](sweep.md)的条件，$N^{99/100}\le L\le N^{1+10^{-6}}$，$r=\lfloor N^{3/5}\rfloor$。$\Delta$ 为附加参数 $h$ 与 $0$ 两张图之差，基准的 $N,L,b$ 不动。定义
$$
     Y_h(x)=R_h(x)+F(x)-N^{-1}z_* g_h(x),\qquad
                  a'_h=(\sum_x Y_h(x)-1-\sum_x F(x))/\chi(h).
$$
$R_h(x)=D_{(0,x)}(0)-D_* g_h(x)$ 按半径 $r$ 算，$F(x)$ 是[全格修正](shift.md#两个格点核)，$z_*$ 是[共同常数 (4)](compare.md#保留共同的常数)。仍记 $\theta=1/50000$，$\theta_1=4\cdot 10^{-6}$，$\epsilon$ 可按两图取大再加 $1/L$。本页证明对任意尺度 $d$、任意中心的光滑窗 $\rho$ 有
$$
   \boxed{\qquad
              |\operatorname{Av}_\rho\Delta Y|
                         \lesssim_* N^{-1-\theta_1}/d.
                  \qquad}                                          \tag{1}
$$
这里均匀权 $1/n$ 也包括在尺度 $L$ 中。由共同常数的定义及[恒等式 (2)](calibrate.md#先消掉随位置不变的系数)，
$$
           N(g_h-G_h)=G_h*(F-Y_h+a'_h g_h),\qquad
                          |a'_h|\lesssim_* N^{-1-\theta}.            \tag{2}
$$
第二式在[大窗估计 (4)](compare.md#保留共同的常数)取 $d=L$，另用 $\sum |F|\lesssim_*1$ 在周期代表盒上成立。本页及下文不再用 $a'_h$ 表示导数。

## 二点变化的粗界

有
$$
 \begin{aligned}
    |\Delta g(x)|&\lesssim_* N^{-1.98}\langle x\rangle,\qquad
          \|\Delta g\|_\infty\lesssim_*N^{-0.99},\\
     \|\nabla\Delta g\|_\infty&\lesssim_* N^{-1.19}.                  \tag{3}
 \end{aligned}
$$
对第一行，从[差分卷积 (9)](calibrate.md#卷积以后)重新代入[大半径的粗界 (6)](wide.md#再用一次较大半径)。在该页以小写 $a$ 所在的式子中，此处仍有 $|a|\lesssim_* N^{-1}$，由粗界取常数窗即得。$R_h+F$ 的 $\epsilon/d^2$ 项直接给 $O_*(\epsilon)$，$1/(N d)$ 项给 $O_*(\langle x\rangle/N)$，$L^{-3}$ 项给 $O_*(1/L)$。所以对于 $V_h(x)=g_h(x)-G_h(x)+J(x)/(b N)$，
$$
        |V_h(x)-V_h(0)|\lesssim_* N^{-1}(\epsilon+\langle x\rangle/N).
$$
两张图相减，$J$ 消去。$G_h$ 与 $G_{h=0}$ 在非零模的乘子差至多 $C L^{-2}/(\lambda(k)+L^{-2})^2$，对位置 $x$ 与零点作差的费用至多 $C\langle x\rangle/L^2$，见[差分频率和](linear.md#结论)。因为 $\Delta g(0)=0$ 得第一行，第二个界直接用 $\epsilon$。

若 $\langle x\rangle\le 3r$，第一行已给所需的一阶格差界。其外在半径 $N^{1/5}$ 内，由[未消去常数的方程 (2)–(3)](torus.md#选取质量的恒等式)和 $g(y)\lesssim \langle y\rangle^{-1}+\epsilon$，每张图的 $|Wg|$ 至多 $C\ell^C N^{-1.6}$。内点一阶差分用 $\Delta g$ 的上界除以半径再加此费用乘半径即得 (3)。

## 接触源与测试的变化

当 $d>N^{2/5}$，直接分别用[大窗估计 (4)](compare.md#保留共同的常数)即得 (1)。以下 $d\le N^{2/5}$。再用[一次插入方程 (10)](torus.md#插入边的方程)，把两次接触源减去行和后的量记为
$$
   C_h(x)=\sum_j T'_{0j}(g_h(x-j)-g_h(x))+\sum_j T'_{xj}g_h(j).
$$
因 $T'$ 也取在 $h$ 图上，先估计其变化。有
$$
   \sup_i\sum_j|\Delta T'_{ij}|\lesssim_* N^{-1.38}.                \tag{4}
$$
确实[修正测试 (7)](torus.md#在真实二点上取对角测试)中的 $B_{zi}$ 只用到距离至多 $2r$ 的 $g$，故由 (3) 得 $|\Delta B_{zi}|\lesssim_* N^{-1.38}\langle i-z\rangle^{-2}$，仍在 $|i-z|\le r$ 内。对 $(I+B)^{-1}$ 作差，在这份差核两侧各乘一份相应的逆。左侧逆的行绝对和有界。右侧逆作用在 $f_z=\langle i-z\rangle^{-2}$ 时，按[同一权上的 Neumann 展开](torus.md#在真实二点上取对角测试)逐点绝对上界为 $C f_z$。最后两份二次倒数卷积一致有界，结合原测试第 $i$ 行绝对和至多 $C f_z$ 得 (4)。

有
$$
       |\operatorname{Av}_\rho\Delta C|\lesssim_* N^{-1-\theta_1}/d .
                                                                    \tag{5}
$$
若 $d\ge N^{1/20}$，两张图可分别将 $C_h$ 换成 $-F$。由[全格还原 (8)](calibrate.md#保留全格修正)的证明，只付 $O_*(\epsilon/d^2+r^{-2}/d+L^{-3})$。注意这里还没含插边方程的分部和高阶误差。若 $d<N^{1/20}$，(4) 足够估计变动的测试。第一项中 $g$ 的变动由 (3) 的格差式及第零行一致有界的一阶矩，至多 $O_*(N^{-1.19})$。第二项若 $|x|\le 2r$，只用距离至多 $4r$ 的 $\Delta g$，故至多 $O_*(N^{-1.38})$。若 $|x|>2r$，由[行界 (9)](torus.md#在真实二点上取对角测试)和 $\|\Delta g\|_\infty$ 更小。这证明 (5)。

## 其余各项

分部至多 $O_*(1/(r^2 d))$，含 $q,h$ 的项至多 $O_*(L^{-2}/d)$，见[展宽端点](recenter.md#一条端点展宽的边在原点)。$Z_e$ 项由[小窗的共同读数 (5)](sweep.md#近圈内两张图用同一窗口)及其后的修正说明，带回 $1/N$ 即已足够。另有 $i=x$ 行的
$$
              \frac1N\sum_{x,j}\rho(x)T'_{xj}F_{(0,x)}(x,j).
$$
对每个测试中心，这个不计 $1/N$ 的量至多 $C/d^2$，因此去掉修正的费用至多 $C\epsilon r/(N d^2)$。在原测试中取 $M=\lfloor N^{1/1000}\rfloor$。两位置均在 $Q_{2M}$ 内时由[固定边的局部响应 (3)](compare.md#一次插入的全部局部响应)有 $\Delta F_{(0,x)}(x,j)=O_*(N^{-3/100})$，乘行和平均得 $O_*(N^{-3/100}/d^2)$。外层不用两图比较，每份只取粗界，行和的平均至多 $C\min(M^{-2},d^{-2})\le C/(M d)$。确实对任意固定 $x$，在外半径 $v\gtrsim M$ 上的原行绝对和至多 $C/v^2$。

最后 $N^{-1}z_*\Delta g$ 用 $|z_*|\lesssim_* M$、(3) 的上确界及 $d\le N^{2/5}$。这些项与 (5) 合并，得到 (1)。
