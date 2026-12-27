# 以普通端质量计费的横向核匹配与稀疏余程

研究推导，待复核。沿用[有场点集](panel.md)，取 $A\subset A_0$，$M$ 为预定充分大奇数。记
$$
     T_*=U/\lambda,\quad \Gamma_s=s^3 U,\qquad
            \widehat D=\widehat T(A)=\sum_{i\in A}\nu_i T_i/j_i .
$$
$V=|\Lambda|$ 仍是确定格点体积。以下先在每张表假设
$$
           \sup_{i\in A}\frac{\lambda}{U^2}
                    \sum_{k\in A}\nu_k \widehat L_{ik}\le R,
                                  \qquad R\ge1 .                    \tag{1}
$$
本页的 $R$ 是行上盖。下文给[横向核匹配](../rowfield/label.md)及[稀疏余程](../rowfield/sparse.md)的带权版本。保留参数的先后顺序和原权幂，不增加任何 $s^{o(1)}$ 的末项。

## 换算

星号 $\star$ 为共同场点，单位一。物理点 $i$ 仍用原始高表的半径和所有原键，在每处外标签上使用[普通端与二荷端的两种换算](panel.md#记号)。$\widehat\mu_{ab},\widehat\Pi_{ab},\widehat\Omega_{ai\mid bk}$ 等于实际路测度除以所有指定的**普通**端的 $l$ 之积。实际场端不除。弱端可一直用单位一，所有估计对弱端实际振幅均线性。若从弱端 $u$ 停下，则前缀及余程合计仍只付原外端。可在余程起点用普通端单位，并在前缀上乘回。物理图的角矩用换算后读数加帽，全文的各个外端核参数仍标在原顶点。


* 以 $\int_E$ 表按 $\nu$ 对 $E$ 中的变量求和，$\sum^*$ 对各枚标记也按 $\nu$。若该点另受场权求和，写成普通端和 $h\int$。$\widehat T_i=T_i/j_i$。$\widehat T_E$ 只对 $A\cap E$ 计费。单点有 $\widehat T_i\le s^{o(1)}$，单点对总时间的贡献也至多 $s^{o(1)}$。这两处只在 $A$ 使用。指定一枚标记 $y$ 的 $\widehat B_y(a,b)=B_y(a,b)/(j_y l_a l_b)$，场腿不除。故两次切口的[一枚访问点](../rowfield/label.md#两个弱端以外只收互不相交的横向核)恒等式仍精确，每个时间因子恰好对应所在点的一枚二荷单位。
* 一切核的乘法、行列和、算子范数均使用 $\nu$。$\sigma_t$ 为 $Q_{2t}$ 的指示除以原格点数并限于两端在 $F$，$\sigma_0$ 为恒等核 $\mathbf1_{i=j\in F}/\nu_i$。$\sigma_t$ 的行列和至多固定常数，按需乘固定系数降到一。按[端点核 (3)](../rowfield/label.md#稀疏矩和剩余的三种读数)取
$$
      J_{ik}=\mathbf1_A(i)\mathbf1_A(k)
                 \frac{\lambda}{C_*R} W_{ik},
       \qquad \psi_{ef}=\sigma_e J\sigma_f,\quad e,f\in\{0,t\},
$$
另取 $\psi_*=\sigma_s$。$W_{ik}=\widehat L_{ik}/b_{d(i,k)}^2$。由 (1) 和 $b_s\lesssim b_{d(i,k)}$，核的行列和可取至多一。


对[匹配结论 (2)–(4)、(9)–(10)](../rowfield/label.md#稀疏矩和剩余的三种读数)，作上述修改、$N=\nu(E), L=\lambda N$、辅助位置数改用 $\nu$ 后，全部成立。在 $R_{\rm field},R_\psi,\mathscr R_t$ 中时间也按 $\widehat D,\widehat T$ 计算，$R_\psi$ 的 $\sum_{a,c}$ 均加 $\nu_a\nu_c$。下文给出费用核对。

## 匹配中的标签次数

关键是只在每个输出的两图合计仍有相同标记数时，才把 $\pm2y$ 的单位定为 $j_y$ 而不是 $l_y^2$。具体如下。

1. [完整词 (5)](../rowfield/label.md#完整图中的二荷中心)中的短偶极表和跨中心普通对都是普通标签，分母每对付 $l_x l_v$。环带辅助位置按 $\nu$ 取，条件密度至多 $C_M t^{-3}$，同时抽任意固定批的密度至多 $C_M t^{-3k'}$。由[点集条件](panel.md#共同条件)，删去固定个好点周围足够小的邻盒、坏对及过好对的坏三元组后，仍有固定比例的 $\nu$ 质量。若邻盒小于 $s^{1-\kappa}$ 且与该最小宽度可比，预先在该固定倍宽度保证同样的体积上盖。
2. [辅助偶极递推](../../../ising-to-o-n/work/xy-cft/amplitude/match.md#递推)的每项将 $i$ 的二荷移至第二份，负二荷 $k$ 只在所接负腿为 $x_k$ 时移至第二份。故两份合计每枚原二荷仍恰出现一次，普通腿恰多出各个辅助偶极。同一二荷的两个伙伴合计计费，用[好组三点](panel.md#共同条件)，不按两条普通边分别付费。

   相反两处 $x,y$ 各附一枚辅助腿 $v,w$ 的六点估计，两边每项的单位都是 $j_xj_y\,l_x l_y\,l_v l_w$。因 $\widehat C(2x-2y)\le\widehat U_x\widehat U_y+2\widehat L_{xy}$，计费仍只用一个 $1+W_{xy}$。这样完整词估计精确保留。
3. 在余图换弱端时，每一中心在原输入有一枚二荷，正中心另有一份普通偶极 $y-v$。换走 $y$ 时，首份留普通 $y$，次份有二荷 $2y$。换走 $v$ 时，首份留二荷 $2y$ 并有 $v$，次份留普通 $y$。也可同时交换 $y,v$，此时首份有 $y,v$，次份有 $2y$。所以仍是同一次数。保留的二荷在路径上接回成时间因子 $T_y/j_y$。未保留的二荷必与其两伙伴共同放宽到完整读数。所有普通端直配或者接场时保留自己的 $l$ 单位。故原 (6) 的系数不变。所列标记不相交，弱端同标记或标签时仍以各自预先标号的端单位计算，不把同址两枚弱端约成一枚二荷。


## 以质量求和

[求和时的匹配](../rowfield/label.md#求和时的匹配)中，普通终点放宽后用 $\int\widehat\mu_{u a}d\nu(a)=\widehat\mu_{u h}/h$。若换成辅助位置，先用 $C_M t^{-3}$ 的密度上盖，再对位于其 $2t$ 内的中心按 $\nu$ 求和，仍只付固定系数。普通终点与时间位置涉及同一个中心时，密度 $t^{-3}$ 的一份支付终点所在邻盒内的 $\widehat T$，补 $N$ 的代价仍为 $L(s/t)^3$。两普通端需留 $\psi_{ef}$ 时，若一端恰为原中心则 $\sigma_0$ 中的 $1/\nu_i$ 正好抵消一次重复求和。其它项同样逐个物理终点先带 $\nu$ 再换场。

由 (1)、[逐行上界](panel.md#共同条件)及 Hölder，
$$
            \sup_{i\in E}\lambda\int_E W_{ik}\,d\nu(k)
                     \lesssim L^{1-1/P_*}
                     \quad\text{或}\quad C R
$$
分别在原局部、全局范围，故全部匹配仍至多用 $R^{M/2}$。在一弱端的高磁位置 $\widehat m_y^p\ge c_0m$，令
$$
      \widehat B_y^p(u,v)
          \lesssim m^{-1}
               \{\widehat K_p(y,u)\widehat B_y^p(v,h)
                     +\widehat K_p(y,v)\widehat B_y^p(u,h)\}
$$
为原[中间端比较](../../../ising-to-o-n/work/xy-cft/amplitude/face.md#通过一个中间端换位)的归一式。这里乘 $\widehat m_y^p$ 后两边同有 $j_y l_y$ 的根单位，因此原去掉 $J_s^+$ 的求和仍由 Ward 和混合好对得到。

在无辅助点的 (9) 中，所有保留 $A$ 点上的 $l_i,j_i$ 及倒数有共同 $s^{o(1)}$ 上界，故任何固定 $M$ 次相乘或拆分都可先逐点换回原来的单位。弱端不拆分，$m_u^p$ 的归一及 $\mathscr R_t$ 中的一切核仍对其线性。不交坏组的附加节省用 $\nu$ 质量的[坏组次数](panel.md#共同条件)。故开根时多出的幂仍只有 $(C_0+o(1))/M$，$C_0$ 不读 $M$。

## 稀疏余程

按[余程 (1)](../rowfield/sparse.md#结论)取 $Z,W,\mathscr R$，使用带帽各核、加权时间与 $\nu$ 质量，低磁点按 $\widehat m_y^p<c_0m$ 判断。则同文 (2)–(6) 的带权版本成立，常数一致。列出余下的三项细节。

* [分档 (7)–(10)](../rowfield/sparse.md#选择集中的尺度)只按所选加权时间抽样，使用局部盒内质量 $\nu(E\cap Q)\lesssim r^3$。当 $r\ge s^{1-\kappa}$，这是上述点集条件。当 $r$ 更小已在剩余档，体积可多付 $s^{o(1)}$，由该处尚有的固定严格幂吸收。若 $r$ 有界，则 $\widehat T_E/T_*\lesssim s^{\gamma+o(1)}/T_*$，且非空 $E$ 的 $L\ge\lambda s^{-o(1)}$，由于 $\alpha<1/2,\ p<3/2,\lambda\le s^{-3}$，严格余量不变。除这些地方以外，局部与全局的求和逐式仅用原文已经确定的指数。


* [两枚终点](../rowfield/sparse.md#两枚终点)中 $\mathcal P_y=\widehat K_p(b,y)/(\widehat m_b^p m)$，满足 $\lambda\int \mathcal P_y d\nu(y)=1$。在高磁点子集 $I$、$\lambda\nu(I)\le1$ 时，原极大值证明用按 $\nu$ 归一的概率权（在原角图即每点权再除 $l_i$），得到 $\lambda\int_I\mathcal P_y d\nu(y)\lesssim(\lambda\nu(I))^{1-\sigma}$。排序可按 $\nu$ 累计质量分块，单点质量至多 $s^{o(1)}\ll 1/\lambda$，除最后一块均可取在 $[1/(2\lambda),1/\lambda]$。第一块按每点**计入后**的累计质量 $z$ 分二进档。由至该点的极大值式，该处 $\mathcal P_y\lesssim(\lambda z)^{-\sigma}$，而 $z\le z_0$ 的全部所选点按 (5) 至多付 $(\lambda z_0)^\alpha$，$\alpha>\sigma$ 正够。其余各块最大值照原来用前一整块平均上估。高磁点全部求和后两个弱端仍只给 $\widehat m_u^p\widehat m_b^p\le\widehat K+\widehat H$。一端接场时同文的环带选择用 $\nu$ 质量，辅助权相对于 $\nu$ 的密度仍至多 $Cs^{-3}$，$Z$ 的坏体积由[点集的局部质量上盖](panel.md#共同条件)控制。


   详细说，所引[极大值 (1)](../../../ising-to-o-n/work/xy-cft/antibubble/maximum.md#比值不等式)本来允许非归一 $f$。取 $f_i=\mathbf1_I(i)\nu_i/(l_i\nu(I))$，则
$$
 \max_{i\in I}\frac{K_p(i,f)}{m_i^p}
          \le C m(\lambda\nu(I))^{-\sigma},\qquad
         K_p(f,f)\le C m^2(\lambda\nu(I))^{-\sigma}
$$
由[普通行 $P_0$ 阶](panel.md#共同条件)及高磁下界。故所需比值式无需原振幅有正底。
* [任意起点到局部盒 (4)](../rowfield/sparse.md#任意起点到一只局部盒)的起点 $u\in F$ 用正常普通端，$k$ 枚切口各用 $1/j_i$，求和各用 $\nu_i$。$r\ge s^{1-\kappa/2}$ 的好位置上，(5) 的匹配求和使用局部质量和 $W_{ik}$ 的 $P_*$ 阶，仍只增 $(s/r)^{3k/P_*}$。余下坏组及更小格上用 $s^{o(1)}$ 的逐点上盖，改用 $\nu$ 求和时损失同样为次幂，按原来的严格余量吸收。所有底层 $r=O(1)$ 的时间也只多付 $s^{o(1)}$。由此恢复该式中无损失的 $C_k m$ 上盖。
