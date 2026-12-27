# 共同终窗下一条内边的完整行和

**研究推导，待复核。** 给出单点三荷整层算子界的一项充分条件。在三分量仍可把每一行精确写成空位上的一次占时乘余图普通响应。条件只对内点的平均，谱矩两端的一切额外行都可消去。本文没有证明该平均界。

## 有限图上的一行

取任意铁磁有限图，零场单位球面，固定整数 $N\ge3$，记 $z=X+\mathrm iY$，第三个实坐标记为 $Z$。取一列点 $x_i$，容许不同编号在同一点，整数 $a_i\in\{2,3\}$，总次数 $m=\sum_i a_i$ 为偶数。给定共同非负窗 $F$，设
$$
        M=M_{\mathbf a}(F)=\pi\left[e^{\bar z_F}
                                      \prod_i z_{x_i}^{a_i}\right]>0.
$$
记 $\Pi_{\mathbf a}$ 为各枚已标号真腿各接一枚 $F$ 的[实际桥 (4)](../traceaxis/active.md#普通链的绝对时间)。这些桥共用预算，质量为 $M$，因为展开中的 $m!$ 与窗端排列消去。减去若干条腿时同样记号，容许次数为零或一。全部已读桥的实际时间记为 $T$，余图平方半径 $p=1-T$，$V_p(y,h)=\pi_p[z_y\bar z_h]$ 计入两端半径。置
$$
 \begin{aligned}
       I_{ij}&=\int V_p(x_i,x_j)\,d\Pi_{\mathbf a-e_i-e_j}\quad(i\ne j),\\
       J_i&=\sum_{j\ne i}a_j I_{ij}.
 \end{aligned}
$$
则
$$
 \boxed{\quad J_i=\int T_{x_i} V_p(x_i,F)^{a_i-2}
                              \,d\Pi_{\mathbf a-a_i e_i}.\quad}       \tag{1}
$$
这里零次幂恒取一。在右侧原有的桥中选中一条 $x_j\to F$，在 $x_i$ 的一段停留中计一枚切口。按[实际时间 (5)](../traceaxis/active.md#普通链的绝对时间)，分开停留时间后恰有两条桥 $x_j\to x_i$ 和 $x_i\to F$。后者与余图另开的 $a_i-2$ 条 $x_i\to F$ 共用同一份预算。先读完除前者以外的全部桥即得 $I_{ij}$。这一步同时说明为何要从分母中删去该点的**全部**腿。

还有一式完全不用路径。写 $R_i=e^{\bar z_F}\prod_{j\ne i}z_{x_j}^{a_j}$，$x=x_i$，则
$$
 \boxed{\begin{aligned}
       J_i&=\pi[R_i(1-N Z_x^2)] &&(a_i=2),\\
       J_i&=2\pi[R_i(Z_x-\tfrac{N+2}{3} Z_x^3) Z_F] &&(a_i=3).
 \end{aligned}}                                                       \tag{2}
$$
原表中所有开放路都在前两轴，故给出这些路径后，第三实轴的读数转入剩余图，见[共同底层 (2)](../traceaxis/color.md#一份公共的底层测度)。在余图上 $\pi_p Z_x^2=p_x/N$，$2\pi_p[Z_xZ_F]=V_p(x,F)$。按旋转不变性，$\pi_p[Z_x^3 Z_F]=3p_x\pi_p[Z_x Z_F]/(N+2)$，由四阶张量三种配法等系数并对前两枚取迹即得。代回 (1) 即为 (2)。两式在原图分别为二阶和三阶球谐插入。特别在热力学极限可直接用 (2) 定义 $J_i$。

## 用根的几何平均保留共同分母

每处任选正负号，取 $U_i=z_{x_i}$ 或 $\bar z_{x_i}$。则
$$
 \boxed{\quad
    0\le\pi\prod_i U_i^{a_i}\le
             M\left(\frac{\sum_i a_i J_i}{m M}\right)^{m/2} .
        \quad}                                                        \tag{3}
$$
确实，正号处取 $u_i=0$，负号处取 $u_i=1$，考虑
$$
 L_i=z_{x_i}+2\mathrm i u_i Z_{x_i}+u_i^2\bar z_{x_i},\qquad
 P(t)=\pi\left[e^{t\bar z_F}\prod_i L_i^{a_i}\right].
$$
每个 $L_i$ 是纵轴同为 $X$ 的零方向乘 $1+u_i^2$。方向系数的双线性缩并满足
$L_i\cdot L_j=2(u_i-u_j)^2$ 和 $L_i\cdot\bar z=2$，这里仅缩并内部指标。由[同纵轴稳定逼近](../insert/phase.md#同一纵轴和多种横向零向量)，给每枚真腿单独取一次源微分后代零，所得 $P$ 右半平面稳定。因为窗腿不能互配，它是度数 $m$ 的实偶多项式，首项系数 $M$。常数项恰为左端角表，由两两缩并相同可见。次高阶只可能有一条真腿内边，故
$$
           [t^{m-2}]P=\sum_{i<j}a_i a_j(u_i-u_j)^2 I_{ij}
                      \le \tfrac12\sum_i a_i J_i.
$$
对 $P(t)=M\prod_{\ell=1}^{m/2}(t^2+\lambda_\ell)$ 中非负的 $\lambda_\ell$ 用算术几何平均即得 (3)。全取 $a_i=3$ 时括号中只剩 $\sum_i J_i/(nM)$，$n$ 为点数。这里没有先分别估计每个 $I_{ij}$。

## 整层谱矩的端点可以重加权

转入三维最近邻模型。在偶周期磁化率端点先取原温度周期热力学极限 $\pi$，采用[一列任意普通伙伴 (2)](../rise/line.md#一列任意普通伙伴)的全部条件和记号，特别
$g_l/g_s\lesssim (s/l)^{1+\delta}$ 于 $l\ge s$。写 $P$ 为沿第一轴的整层正转移。取偶数 $D\asymp As$，$A$ 足够大固定，欲估计
$$
                 K=P^{D/2} z_0^3 P^{D/2}.
$$
固定 $s,D$ 后，取偶数 $n$ 带，中面依次为 $x_i=((i-1/2)D,0,0)$，$1\le i\le n$，正负交替，各 $a_i=3$。取任意固定格层角单项式 $v$ 作为两端测试，在首尾面放 $v$ 和反射共轭。令 $E$ 是两端出现的全部位置。可将该表各点 $y\in E$ 另乘 $|z_y|^6$，只付常数 $C_v$。确实，给出各点平面振幅以后，角表的条件平均非负且随振幅增大，由[两块格条件及圆周单调性](../../os/vector/cluster.md#振幅单调差与正链权)，原平均乘上 $\prod_{y\in E}\pi |z_y|^6$ 即为补腿以后平均的下界。此时端点各方向非零次数均可拆成二或三，作为额外的 $a_i$，故 $m=3n+O_v(1)$。

各中面取[上述一列窗](../rise/line.md#从胞平均回到点)中的 $F_i$，固定 $0<\alpha<\delta$，在 (1)–(3) 用
$$
            F=F_0+t\mathbf1_E,\qquad F_0=\sum_{i=1}^n F_i,\quad
                              t=n^{1+\alpha}.
$$
则有
$$
 \boxed{\quad
        M\le (C\sqrt{k_s})^n e^{o_{s,D,v}(n)},\qquad
               \sum_{i>n} a_i J_i/M=o_{s,D,v}(n).
       \quad}                                                        \tag{4}
$$
常数 $C$ 不读格距、带数和端点测试，余项先固定 $s,D,v$ 再送 $n$。

先证首式。按[同号源的 Rayleigh 界](../../continuity/cone-source.md#两个独立荷源及定向作用)，
$$
              M\le\prod_i \pi[z_{x_i}^{a_i}\bar z_F^{a_i}]/a_i! .
$$
即正源逐次微分，新增一批腿的条件增比在已微分其它腿后只降。各端点额外因子用 $\|F\|_1=O_{s,v}(t)$ 只付固定次多项式。内点 $i$ 的 $F_0$ 三次项由上述一列伙伴式至多 $C\sqrt{k_s}$。混入端点的项可逐枚以同号 Rayleigh 放大为普通二点之积。写 $h_i=\min(i,n+1-i)$，则 $V_1(x_i,F_0)\le C_s$ 及 $V_1(x_i,\mathbf1_E)\le C_{s,D,v} h_i^{-1-\delta}$，由轴值上界及严格向外幂。故第 $i$ 项至多
$$
     C\sqrt{k_s}\left(1+C_{s,D,v}t h_i^{-1-\delta}\right)^3 .
$$
这一步允许括号里的常数读 $1/\sqrt{k_s}$。取对数求和，括号只付 $O_{s,D,v}(t^{1/(1+\delta)})=o_{s,D,v}(n)$，由单调积分比较即得。

对每一额外端组，写 $y=x_i$，$a=a_i$。在 $M_{\mathbf a-a e_i}$ 展开的每一项上，令 $r$ 为窗端落在 $y$ 的次数。只在该点增加 $a$ 枚窗端并补齐真腿，系数比为 $t^a r!/(r+a)!$，新角表多出 $|z_y|^{2a}$。不同项送进不同项。再用一次上面的振幅比较，
$$
                 M\ge \pi[|z_y|^{2a}](t/m)^a M_{\mathbf a-a e_i}.
$$
另一方面，(1) 用 $T_y\le1$ 和 $V_p(y,F)\le\|F\|_1$ 即得
$$
              J_i/M \le C_{s,D,v}(m/t)^a\,t^{a-2}
                 \le C_{s,D,v} n^{1-2\alpha}.
$$
这证明了 (4)。重加权超过线性是为了约掉端点上可能出现的全部窗端阶乘，低于向外幂则保住内列的指数价格。

## 尚需的平均界

在上述共同窗和正真腿下，若对每一固定 $s,D,v$ 有
$$
             \liminf_{n\to\infty,\ 2\mid n}
                    \frac1n\sum_{i=1}^n J_i/M\le C_0                 \tag{5}
$$
且 $C_0$ 一致，则 $\|K\|\lesssim\sqrt{k_s}$。事实上 (3)–(4) 给 $\langle v,(K^*K)^{n/2}v\rangle^{1/n}$ 的同一上界，沿达到下极限的子列即可。谱根有极限，格层角单项式足以检测谱顶，理由见[逼近谱顶](../harmonic/shelter.md#逼近谱顶)。实际上 (3) 也允许把 (5) 的被估量乘以
$(M^{1/n}/\sqrt{k_s})^{2n/m}$，由于 (4) 此因子在极限中有上界。

(5) 中端点仍参与内点行的背景。每个内点分母和分子在同一删空表上分别为
$$
       \int \pi_p[z_{x_i}^3\bar z_F^3]/6\,d\Pi_{\mathbf a-3e_i},
 \qquad \int T_{x_i} V_p(x_i,F)\,d\Pi_{\mathbf a-3e_i}.
$$
二荷空位时间的[已有估计](../harmonic/axialtime.md#留空一带的星形价格)使用另一种正负交替的带背景。在这里，即使能取到该估计，仍须保留余图响应，并按共同分母给出三荷的单位。

## 逐个伸缩角度只须几何平均

还有一个更弱的充分条件，端点不再需要超线性的附加窗重。对于平衡角表，记 $I$ 是负号组，$\sum_{i\in I}a_i=m/2$，则
$$
 \boxed{\quad \pi\prod_i U_i^{a_i}
           \le M\min_{B=I,I^c}\prod_{i\in B}(J_i/M)^{a_i}
           \le M\prod_i(J_i/M)^{a_i/2}.\quad}                        \tag{6}
$$
确实在 (3) 的证明中，对 $i\in I$ 让 $u_i$ 自由取正实数，其余仍取零。各个 $L_i$ 仍是同纵轴零方向的正倍数，且同 $\bar z$ 的收缩未变。常数项中 $I^c$ 的腿不能互接，恰好用完 $I$ 中的全部腿。于是
$$
      P(0)=\left(\prod_{i\in I}u_i^{2a_i}\right)\pi\prod_i U_i^{a_i},
  \qquad
      [t^{m-2}]P\le\sum_{i\in I}a_i u_i^2 J_i,
$$
后式用 $(u_i-u_j)^2\le u_i^2+u_j^2$。取 $u_i^2=M/(J_i+\varepsilon)$，根的算术平均至多一。令 $\varepsilon\downarrow0$ 即得 $I$ 的界。共轭整个角表给出 $I^c$ 的界。

仍取 (4) 的整层谱矩，现只令 $F=F_0+\mathbf1_E$。首式由单调性保留，第二式只需每个额外端组有 $J_i/M\le C_{s,D,v}n^4$，按其证明取 $t=1$、$\|F\|_1=O_{s,D,v}(n)$ 即得。若 $I_0$ 为内列的奇数或偶数编号集，则 (5) 可以改用
$$
      \liminf_{n\to\infty,\ 2\mid n}
        \left(\frac{M^{1/n}}{\sqrt{k_s}}\right)
        \min_{I_0}
          \left(\prod_{i\in I_0}J_i/M^{n/2}\right)^{3/n}\le C_0,      \tag{7}
$$
其中括号内的乘积表示 $\big(\prod_{i\in I_0}J_i\big)/M^{n/2}$。由 (6) 取 $n$ 次根，端组的固定次多项式费用消失，得到同一个整层结论。因此对未另乘首因子的几何平均给出统一上界也够。这里没有用 $M$ 的任何下界或假定各个 $J_i/M$ 相互可比。

## 用一项纯角矩的导数读出差额

对 $a_i=3$ 还有一个可直接接同号源的方法。用 $D_x$ 表示终窗 $F$ 沿 $\delta_x$ 求导。则
$$
 \boxed{\quad
       J_i=\frac{(N+2)D_x M_{\mathbf a-e_i}
                           -4 M_{\mathbf a-2e_i}}{N-2},
       \qquad x=x_i .\quad}                                        \tag{8}
$$
在 (3) 的多项式中只开 $u_i$。取 $u_i^2 t^{m-2}$ 的系数，内边计数给 $3J_i$。直接展开 $L_i^3$ 则给
$$
               3\pi[R_i z_x(|z_x|^2-4 Z_x^2)] .
$$
其余 $N-2$ 个实坐标在 $R_i z_x$ 下完全等价，可把 $Z_x^2$ 换成 $(1-|z_x|^2)/(N-2)$。第一种读数 $\pi[R_i z_x|z_x|^2]$ 正是 $D_x M_{\mathbf a-e_i}$，故得 (8)。这也给出
$$
       \frac4{N+2}\le
          \frac{D_x M_{\mathbf a-e_i}}{M_{\mathbf a-2e_i}}\le1 .
$$
下界是 (1)，上界由给出平面振幅后的角表非负得到。三分量的差额为 $5D_x M_{\mathbf a-e_i}-4M_{\mathbf a-2e_i}$。在三荷比小的档位，若单独放大导数项，容易损失 (7) 需要的精度。
