# 固定去主模精度时的逆矩与倒亏损尺度

**研究推导，待复核。** 把[未接场的多桥下界](unseen.md)与[同总方差的真实配分差](anisotropy.md)推进到固定的小正精度。任一严格超过阈值的测试，其对数下界可取四阶亏损的倒数乘固定正常数，依概率成立。证明对每一固定有限分量数都适用，代价取决于初图的平方谱和。无需估计极端实场下格点自身二荷的高次指数矩。

## 结论

取[去主模试验的有限图列](unseen.md#设定)，$N\ge3$，$K$ 是一根实轴 $Y_i^1=w_i s_i^1$ 的初图二点阵，$Kv=v>0$，$\|v\|=1$，$\|K\|_{\rm HS}$ 一致有界。$M=v^{\mathsf T}Y$，$d=1-\langle M_1^4\rangle_0/3\to0$，$P=I-vv^{\mathsf T}$。照旧设
$$
   \theta=t\delta,\qquad \lambda=1-\delta,\qquad
   \gamma=1+(t-1)\delta,\qquad c_N=\frac N{N+2}.
$$
$t$ 为固定正数，$Q$ 为固定实半正定色阵。沿用[实场配分](anisotropy.md#结论) $Z_Q(\xi)$ 及[未接场路径](unseen.md#设定) $U_k(\xi)$，先在标准高斯表 $\xi$ 下使用。令
$$
 \begin{array}{ll}
    R=\delta^k U_k(\xi),&
       b_*=t(1-c_N)-1,\quad k\ge1\ \text{固定},\\[2mm]
    R=Z_Q(\xi)/Z_{tI}(\xi),&
       b_*=t-1-u-c_N(\bar q-u),\quad
       u=\lambda_{\min}(Q),\quad\bar q=\operatorname{tr}Q/N .
 \end{array}
$$
两行分别使用，每行假设自己的 $b_*>0$。则对任意 $c<b_*^2/2$，可选 $\delta_0>0$，使
$$
 \boxed{\qquad
     \sqrt{d\log(1/d)}\ll\delta\le\delta_0
       \quad\Longrightarrow\quad
               \Pr\{\log R\ge c\,\delta^2/d\}\longrightarrow1 .
 \qquad}                                                          \tag{1}
$$
这里 $\ll$ 表左边除以右边趋零。容许 $\delta$ 取固定小正数。也可在 $Z_{tI}/\mathbb E_\Gamma Z_{tI}$ 倾斜的真实报告下使用 (1)，$\Gamma$ 为标准高斯。若 $\delta\to0$，则[纯噪声逼近及主磁后验式 (1)](unseen.md#结论)一并成立。特别在三维最近邻、偶周期磁化率端点指定周期热力学极限、W 及可积二荷纪录，取该页同一个盒主窗即可。此处没有给这些量的相反上界。

## 任意实场下横向平方谱和

在原图加 $hM_1$，$h=\sqrt{2a}>0$，记横轴二点为 $G_h$，纵轴均值列为 $m_h$，$L(a)=\langle e^{hM_1}\rangle_0$，置
$$
                     \epsilon(a)=1-\log L(a)/a .
$$
有
$$
 \boxed{\qquad
  G_h v=m_h/h\le v,\qquad
       \|G_h\|_{\rm HS}^2\le C(1+a),\qquad
                         \|P m_h\|^2\le 4a\epsilon(a).
 \qquad}                                                          \tag{2}
$$
首式由共同转动及[逐点均值界 (3)](unseen.md#原图实场)。横轴二点非负，故 $\|G_h\|_{\rm op}\le1$。末式用 $m_h\ge0$ 与
$$
  \|P m_h\|^2\le h^2-h v^{\mathsf T}m_h
       =2a(1-(\log L)'(a)),\qquad
                      1-(\log L)'(a)\le2\epsilon(a).
$$
对根乘积逐因子看后一个不等式，只需 $x^2/(1+x)\le2(x-\log(1+x))$。此后还用 $\epsilon(a)\le ad/2$。

中间不等式只需一次固定小精度 $s$ 的横轴高斯报告 $\sqrt s\, Y^2+\xi'$，**不去主模**。记强度 $h$ 和零场的报告律为 $\nu,\nu_0$。输入换律的相对熵至多 $2a$，故 $D(\nu\Vert\nu_0)\le2a$。由[中心化重叠 (2)](../largefield/center.md#同一图或两份独立图上的重叠)，$\int(d\nu_0/d\Gamma')^2 d\Gamma'\le C$，$\Gamma'$ 为本报告的标准噪声。用熵对偶于 $\log(d\nu_0/d\Gamma')$ 得
$$
       D(\nu\Vert\Gamma')\le 2D(\nu\Vert\nu_0)+\log C .
$$
另一方面 $\nu$ 的协方差是 $I+sG_h$，故去掉它到同协方差高斯的非负相对熵，余下
$$
     D(\nu\Vert\Gamma')\ge\tfrac12\operatorname{tr}
            \left(sG_h-\log(I+sG_h)\right)\ge c_s\|G_h\|_{\rm HS}^2 .
$$
最后用算子范数至多一，得到 (2)。

## 各轴的报告只付平方精度

以 $X$ 记强度 $h$ 下任一根轴的居中列，撇号为独立同律。存在与 $h$ 无关的 $s_0>0$，使
$$
     0\le\log \mathbb E_h\exp(s X^{\mathsf T} P X')
                       \le C s^2\|G_h\|_{\rm HS}^2
                           \qquad(0\le s\le s_0) .                 \tag{3}
$$
对左侧的指数期望按次数展开，每一系数都是矩张量的平方范数除以阶乘，故可以去掉投影。按[中心化单腿 (1)](../largefield/center.md#中心化单腿)，选位置权为 $v$，$k$ 阶矩平方和由 $C^k$ 乘下列图和控制。每个标号指向另一标号，箭头 $i\to j$ 权为 $G_h(i,j)v_i/v_j$，位置均求和。每枚入树的叶按 (2) 删除后至多付一。长 $l\ge2$ 的圈付 $\operatorname{tr}G_h^l\le\|G_h\|_{\rm HS}^2$。恰 $j$ 圈的图数至多 $C^k k!/j!$，确实先依次列出各圈的长度及有序顶点表，若其总长为 $b$，有至多 $2^k$ 种长度表、$k!/(k-b)!$ 种标号表。余下的 $k-b$ 枚箭头有至多 $k^{k-b}$ 种，除去圈的排列，用 $k^{k-b}/(k-b)!\le e^k$ 即可。因而除常数项外，上界为
$$
          \frac{\exp(C^2s^2\|G_h\|_{\rm HS}^2)-1}{1-Cs}.
$$
这就给出 (3)。

设 $Q$ 仍为固定色阵，在色特征基中把第一轴放在一个特征方向，读 $\sqrt\delta\, P Y Q^{1/2}+\xi$，以 $L_\delta^*$ 表报告密度，相对于 $\Gamma$。允许先按任一事件 $E$ 筛选输入，要求概率至少固定 $\beta>0$。另可像[开完实场桥的试验](unseen.md#两个趋于纯噪声的试验)一样在 $\mathcal B(a)$ 中按桥表筛选，再在余量上用原边抽自旋。后一种试验取 $Q=tI$。两种情况均有
$$
 \boxed{\quad
       \log\int (L_{4\delta}^*)^2\,d\Gamma
             \le C_Q\big[\delta^2(1+a)+\delta a\epsilon(a)\big]
                                        +2\log(1/\beta).
       \quad}                                                       \tag{4}
$$
精度上界可依赖 $Q,N$。余图报告可以去掉含 $\epsilon(a)$ 的项。

先去事件限制。在原图上先用居中信号，在余图上不用居中。每个轴的边缘信号分别按 (3) 取界。余图上只看一个轴时，将实场桥全部放到另一根轴，故当前轴正好是实场的横轴。对于全色报告，密度四次方的积分用四份信号展开，得到对每对不同信号的对应轴内积乘 $4\delta Q_{jj}$ 后求和再取指数。按轴和六个副本对用 Hölder，再由 (2)–(3)，其对数至多 $C_Q\delta^2(1+a)$。若需加回原图均值，这在报告上是平移 $b$，$\|b\|^2\le C_Q\delta a\epsilon(a)$。平移前的密度为 $l$ 时，平移后的平方积分为
$$
   \int l(y)^2 e^{b\cdot y+|b|^2/2}\,d\Gamma(y)
         \le \|l\|_4^2 e^{3|b|^2/2}.
$$
最后筛选将每个密度至多乘 $1/\beta$，即得 (4)。

## 从正矩直接传到逆矩

在上述任何一个试验上，
$$
                  \int\frac{d\Gamma}{L_\delta^*}
                      \le \int (L_{4\delta}^*)^2\,d\Gamma .         \tag{5}
$$
这里输入筛选和 $Q$ 在两边相同。给一份简证。对高斯平均
$S_z f(y)=\int f(e^{-z}y+\sqrt{1-e^{-2z}}x)\,d\Gamma(x)$，
有 $L_\delta^*=S_{\log2}L_{4\delta}^*$。沿 $p(z)=1-e^{2z}/2$，
$\log\|S_z f\|_{p(z)}$ 不减，零次按对数平均。确实对有正上下界的光滑正函数，令 $g=S_z f$，求导为
$$
 \frac{p'\operatorname{Ent}_\Gamma(g^p)/p^2
                    +(1-p)\int g^{p-2}|\nabla g|^2\,d\Gamma}
      {\int g^p\,d\Gamma}\ge0 .
$$
此处 $\operatorname{Ent}_\Gamma(F)=\int F\log(F/\int F\,d\Gamma)d\Gamma$，
$\operatorname{Ent}_\Gamma(g^p)\le(p^2/2)\int g^{p-2}|\nabla g|^2\,d\Gamma$ 由对 $F=g^p$ 积分熵导数得到。即 $\operatorname{Ent}_\Gamma(F)=\int_0^\infty\int|\nabla S_zF|^2/(S_zF)\,d\Gamma\,dz$，在被积式用梯度与平均交换及 Cauchy。过零点连续。故
$\int(S_{\log2} f)^{-1}d\Gamma\le(\int\sqrt f\,d\Gamma)^{-2}\le\int f^2\,d\Gamma$，
后一步对积分一的 $f$ 用 Hölder。对一般概率密度先取上下截断并平滑，再用收敛和 Fatou 即可。

## 移到固定精度

令 $a=b\delta/d$，$b>0$ 固定。下面两次应用的事件概率均有与 $\delta$ 无关的正下界（可依赖所取的严格余量）。所以 (4)–(5) 给
$$
       \log L_\delta^*(\xi)
          \ge -C_{b,Q}\delta^3/d-o_{\Pr}(\delta^2/d) .              \tag{6}
$$
确实 $\epsilon(a)\le b\delta/2$，将固定常数和任一缓慢发散量并入小项，用 Markov 即得。

* 对未接场桥，在[保留新增边切口 (5)](unseen.md#保留所有新增边切口)用事件 $m\ge k,D\le c'a$，$c_N<c'<1$。同该页得到
$$
       \log[Z_{tI}(\xi)U_k(\xi)]
            \ge \log L(a)-a/\gamma-t\delta c'a
                               +\log L_\delta^*(\xi)-O(1).
$$
* 对真实压强，取
$$
      E=\{V_Q\ge-2a[u+c_N(\bar q-u)+\epsilon]\},
$$
$\epsilon>0$ 固定。由[二次式的两阶估计](anisotropy.md#大场下要控制的二次式)的同一证明，有 $\|V_Q\|_{L^2(h)}\le C_Q a$。这里只须在该处用 (2) 的 $\|G_h\|_{\rm HS}=O(\sqrt{1+a})$。与均值下界合用，Cauchy 给出 $\Pr_h(E)\ge c_{Q,\epsilon}>0$。先用 $hM_1-a/\gamma$ 下界 $\gamma|M|^2/2$，再限制到此事件，即得
$$
       \log Z_Q(\xi)
            \ge \log L(a)-a/\gamma
                 -\delta a[u+c_N(\bar q-u)+\epsilon]
                                   +\log L_\delta^*(\xi)-O(1).
$$

两式都用 $\log L(a)\ge a-a^2d/2$。分母在 $\Gamma$ 下有
$\log Z_{tI}(\xi)\le (N/2)\log(1/\delta)+O_{\Pr}(1)$，因为均值至多 $\delta^{-N/2}$。乘 $d/\delta^2$ 后先取 $b=b_*$，再选 $c'-c_N$ 或 $\epsilon$ 足够小，最后取 $\delta_0$ 足够小，(6) 的误差即被吸收。这证明 (1)。

转到真实报告，按[先验混合](unseen.md#两个趋于纯噪声的试验)先截在辅助高斯变量的任一固定球上。在球内 $a=O(1/\delta)$，(4) 的代价 $O(\delta+d/\delta)$，故这些报告相对纯噪声二阶矩一致有界，$\delta\to0$ 时甚至趋一。球外先验权可以一致压小，因为 $d/\delta^2\to0$。所以纯噪声下小概率事件传到真实报告，$\delta\to0$ 时总变差及主磁条件矩也如前。

## 用磁实场的实际宽度

还可不取 $a=b\delta/d$。固定任一行 $b_*>0$，取充分小的固定 $\delta>0$。只要 $a\to\infty$ 且
$$
                     \epsilon(a)\le\delta b_*/4 ,
$$
就有
$$
        \Pr\{\log R\ge \delta b_* a/2\}\longrightarrow1 .           \tag{7}
$$
因为两次事件筛选仍适用，(6) 右侧改为 $-C\delta^2 a-o_{\Pr}(\delta a)$，再用 $\log L(a)=a-a\epsilon(a)$ 即可。这在已有的大实场下界超过倒亏损尺度时仍可保留。
