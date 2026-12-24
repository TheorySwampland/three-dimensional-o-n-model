# 单条真实桥在任意两层之间的前缀亲和度

**研究推导，待复核。** 三维最近邻零场铁磁单位球面模型，固定有限 $N\ge2$，取[周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 的平移不变态，先送偶周期图热力学极限。记 $z_i=s_i^1+\mathrm i s_i^2$，$G(x)=\langle z_0\bar z_x\rangle$。不要求 W、二荷纪录或磁振幅正下界。

取非负径向光滑函数 $f$，支于 $0.95<|x|<1.05$，在 $0.98\le|x|\le1.02$ 上有严格正下界，规范为
$$
                       \int\frac{f(x)}{4\pi|x|}\,dx=\frac12 .
$$
用 $v_L(i)=L^{-2} f(i/L)$ 作终点窗。给充分大的二进半径 $r\le s$，起点 $p$ 是支于 $|x|\le r/1000$ 的任意格点概率。读一条 $p\to v_L$ 的[普通桥](../traceaxis/active.md#普通链的绝对时间)，在首次到达 $|x|\ge r/100$ 时停下，不预付到达点的停留，记这份已读资料的未归一测度为 $\mu_L$，$L=r,s$。可读全部起点、格步及实际时间，不读真实终点。这里的路径权已除一次真空配分。对任一格点 $y$ 在停止球以外，记同样的终点为单点 $y$ 时的测度为 $\mu_y^{\rm pt}$。每种实际终点都必经过上述停止。

## 结论

写 $D=\Delta_{\rm lat}^2 G$。对二进 $L$ 置
$$
 \begin{aligned}
       e_L&=L^{-1}+\sqrt{L^5 D(\lfloor cL\rfloor e_1)},&
       E_L&=\sum_{\ell\ge0} 2^{-\ell} e_{2^\ell L},\\
       F(L)&=\frac1L\sum_{y\in\mathbb Z^2}
                              [G(L,y)-G(2L,y)] .
 \end{aligned}
$$
$c>0$ 是固定充分小的常数。[格点 Laplace 能量](../summable/laplacian.md#结论)给 $\sum_L E_L^2<\infty$，而[横向零动量](../arrival/flux.md#横向零动量的差分)给 $0\le F(2L)\le F(L)\lesssim1$。有
$$
  \boxed{\qquad
       \int(\sqrt{d\mu_r}-\sqrt{d\mu_s})^2
          \ \le\ C\big(E_r^2+E_s^2+F(r)-F(s)\big).
         \qquad}                                                    \tag{1}
$$
任意共同支配测度均可用于左边。特别对相邻层取所有 $p$ 的上确界再沿二进半径求和，结果有限。也允许取任意一组内部不交的二进端点区间，在每段用不同起点及停止球。若只取任意 $s\ge r$，右边随 $r\to\infty$ 一致趋零。若沿所取两端的质量都具有正下界，改成概率后的同一距离平方也满足 (1)，常数另依赖质量下界。

下面给出较强的二次型。取六张面 $x_i=\pm r/2$，镜射记作 $\theta$，令
$$
        \nu_\theta=r\sum_y p^\theta(y)\mu_y^{\rm pt},\qquad
                                \nu=\sum_\theta\nu_\theta .
$$
其中 $p^\theta$ 是 $p$ 的镜像窗。则
$$
 \begin{aligned}
   \left|\int a\,d(\mu_s-\mu_r)\right|^2
       &\le C\big(E_r^2+E_s^2+F(r)-F(s)\big)\int |a|^2\,d\nu ,
                                                                 \tag{2}\\
                     \nu(B)&\le C\mu_r(B)+C e_r^2                  \tag{3}
 \end{aligned}
$$
对任意有界前缀读数 $a$ 和任意可测前缀事件 $B$ 成立。$\nu$ 的总量有绝对上界，由红外点值 $G(x)\lesssim(1+|x|)^{-1}$ 即得。

## 前缀是一枚局部带荷读数

按[未闭合端的反射](../driven/prefix.md#未闭合端的反射范数)只保留一条前缀。这里把它直接写成原图上支在 $|x|\le r/100+2$ 的函数 $U_a$，使
$$
           u(y):=\langle U_a\bar z_y\rangle=\mu_y^{\rm pt}(a),
             \qquad
           \langle U_a\,\Theta U_a\rangle
                      \le r^{-1}\nu_\theta(|a|^2).
                                                                    \tag{4}
$$
$\Theta$ 是反射 $\theta$ 加复共轭。右式对应每张所取面。具体把前缀起点权、已走步权 $(\beta_*/2)$ 的乘积、所有已用停留的 Lebesgue 元乘以 $a$。以 $q_i=1-T_i$ 表已扣时间后的余量，$b$ 是停步到达点。限制 $q_i>0$ 后再乘
$$
       \sqrt{q_b}\,z_b
            \left(\prod_i q_i^{N/2-1}\right)
       \exp\left\{\beta_*\sum_{ij\ {\rm 邻边}}
                    (\sqrt{q_i q_j}-1)s_i\cdot s_j\right\}
$$
并对前缀求和积分，即为 $U_a$，每条无向邻边只计一次。此式在固定 $r$ 时给有界局部函数。事实上指数由有限盒边数控制，每个点上 $n_i$ 次已用停留的体积至多 $1/n_i!$，可用步数和盒中点数的多项式定次指数级数求和。更直接地，若盒中有 $b_0$ 个点，步数 $n$ 的总时间体积至多 $b_0^n/n!$。因此可从周期图传到极限。

第一式由[绝对时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)直接拼接。反射平方中两份已读部分连同邻边支撑互离，两个改半径因子相乘就是共同扣量。在其余图把两枚活动端接成普通桥的中段，即给从 $p$ 到 $p^\theta$ 的完整桥，在两端分别读同样的首次停止。两球分离，停步可从各自起端唯一恢复。按两份筛选作 Cauchy 并用反射对称，得到第二式。$U_a$ 的内部总荷为一，故均值为零。其它方向也可先把 $U_a$ 换为实部、虚部来用实标量的估计。

## 端点函数的 Laplace

由[从近反射到远反射 (1)](../../continuity/prediction.md#结论)，$U_a$ 在六张距离 $l\ge r/2$ 的面上的反射范数至多
$$
                   C l^{-1/2} B_a,\qquad
                   B_a=\nu(|a|^2)^{1/2}.
$$
对 $|y|\asymp L$，$L\ge r$，且 $|y|\ge0.94r$，按最大坐标在 $U_a$ 与 $z_y$ 间取镜面，面距原点至少 $r/2$，两端各留 $c_0 L$ 间隙，$c_0$ 固定充分小。对最小层可直接取面距 $r/2$，因为 $0.94/\sqrt3>1/2$。反射 Cauchy 及[插入的轴向界](../summable/laplacian.md#离开原点的界)给
$$
       |u(y)|\lesssim B_a/L,\qquad
         |\Delta_{\rm lat} u(y)|
                                    \lesssim e_L B_a/L^3 .          \tag{5}
$$
同一证明配合[跨空带微分](../../continuity/prediction.md#跨空带的微分)给普通一、二阶格差分别受 $C B_a/L^2,C B_a/L^3$ 控制。关于过零点的第一坐标反射取偶部时，各界照用。将来 $L$ 壳取 $0.94L\le |y|\le 2L$ 即足够。

## 用球壳支配镜像端

对 $a=\mathbf1_B$，式 (4) 的 $u$ 在停止球外非负。任一镜像端的可能位置 $y_0$ 满足 $||y_0|-r|\le r/1000$。由格点局部平均估计，
$$
       u(y_0)\le C r^{-3}\sum_{|y-y_0|\le r/100} u(y)
                     +C r^2\max_{|y-y_0|\le r/100}
                                               |\Delta_{\rm lat}u(y)|.
$$
核对这条初等估计。取格点 $-\Delta_{\rm lat}$ 的全空间 Green 函数 $K$，有 $|K(x)|\lesssim(1+|x|)^{-1}$、$|\nabla K(x)|\lesssim(1+|x|)^{-2}$。由 Fourier 乘子 $(2\sum_i(1-\cos p_i))^{-1}$ 可直接得到，两者在 $|p|\asymp l$ 小频率壳上的绝对积分分别为 $O(l),O(l^2)$，沿最大 $|x_i|$ 分部三次再乘 $O((|x|l)^{-3})$，对二进壳求和即可。以 $K(y-y_0)$ 乘光滑截断，支在半径 $r/110$ 内、半径 $r/200$ 内为一。负 Laplace 是 $\delta_{y_0}$ 加大小 $O(r^{-3})$ 的环上误差，而截断核的一次范数为 $O(r^2)$。分部即得所述不等式。

第一项用 $f$ 的壳上正下界，第二项用 (5)。平均 $y_0$、乘 $r$ 并加六面，得
$$
                \nu(B)\le C\mu_r(B)+C e_r\sqrt{\nu(B)} .
$$
吸收即是 (3)。这里不用改半径后图上的逐路径 Harnack 比较。

## 球壳和横向零动量的精确比较

记 $U_a^+$ 为 $U_a$ 关于过零点的第一坐标反射的偶部，$u^+$ 为同一反射下 $u$ 的偶部。置
$$
            \Phi_a(L)=\frac1L\sum_{y\in\mathbb Z^2}
                                 [u^+(L,y)-u^+(2L,y)] .
$$
由普通二阶格差界及偶性，$|y|\ge 4L$ 时每个括号 $O(L^2 B_a/|y|^3)$，故绝对可和。对 $L=r,s$ 有
$$
                     |\mu_L(a)-\Phi_a(L)|\le C E_L B_a .             \tag{6}
$$

定义格点上两个势
$$
   H_L(x)=\int\frac{f(v)}{4\pi |x/L-v|}\,dv,\qquad
   P_L(x)=\tfrac12
       \begin{cases}
         1,& |x_1|\le L,\\
         2-|x_1|/L,&L\le |x_1|\le 2L,\\
         0,& |x_1|\ge2L.
       \end{cases}
$$
$H_L=P_L=1/2$ 于 $|x|\le0.95L$，用径向性及内部调和。$-\Delta_{\rm lat} P_L$ 是在四张面上的离散测度，各权 $\pm1/(2L)$，内正外负，按同一横坐标求差后与 $u$ 配对正是 $\Phi_a(L)$。对 $R\ge L$，在 $0.94R\le|x|\le2R$ 有
$$
          |-\Delta_{\rm lat} H_L(x)-v_L(x)|\le C L/R^5 .
$$
确实在 $R\asymp L$ 只用平滑 Newton 势的四阶导数，在远端用 $H_L(x)=c_f L/|x|$。内侧更小的球中两边差恒零。故用 (5)，全部离散化费用为 $O(B_a/L^2)$。

在上述 $R$ 壳上，
$$
                 \sum_x|P_L(x)-H_L(x)|\le C L R^2 .
$$
这里 $P_L$ 只占横向面积 $O(R^2)$、厚度 $O(L)$ 的带。故将差势的格点 Laplace 移到 $u$ 后，按 (5) 在壳上只付 $C (L/R)e_R B_a$。分部可先对 $u$ 乘以在半径 $M$ 内为一、半径 $2M$ 外为零的光滑径向截断。多出的项用普通一阶格差及上述带的体积，至多 $C(L/M)B_a$。四张面上的截断差也收敛到 $\Phi_a(L)$，因横距 $\asymp M$ 时两张同侧面上的截断因子相差 $O((L/M)^2)$，其余用已证的横尾绝对可和性。取 $M\to\infty$ 再对 $R=2^\ell L$ 求和，得到 (6)。

## 利用通量的正矩阵

把 $U_a^+,z_0$ 作为一对偶读数，记
$$
  \mathcal F_{P,Q}(L)=\frac1L\sum_{y\in\mathbb Z^2}
      \left[\langle P\,\tau_{(L,y)}\overline Q\rangle-
                  \langle P\,\tau_{(2L,y)}\overline Q\rangle\right].
$$
由[横向零动量的差分](../arrival/flux.md#横向零动量的差分)对应的转移谱证明，
$$
             0\preceq\mathcal F(s)\preceq \mathcal F(r),\qquad
                  \mathcal F_{U_a^+,U_a^+}(r)\lesssim B_a^2 .
                                                                    \tag{7}
$$
补充核对近面。$U_a^+$ 在距原点 $r/2$ 的六个面上反射平方至多 $B_a^2/r$。因此 $L=r$ 时，两端相隔 $r$ 的横向任意移位相关均至多 $B_a^2/r$，只需在中间面作 Cauchy。$|y|\ge 16r$ 时，用远反射衰减及普通二阶差分，括号至多 $C B_a^2 r^2/|y|^3$。其它两组矩阵元同理。各横尾绝对可和后先用横向 Fejér 权取同一对反射向量，法向乘子是 $\int_1^2 E\exp[-(vL-2l_0)E]\,dv$，$l_0=r/4$，随 $L$ 不增。这里在距 $l_0$ 的面上只需固定 $r$ 有限的范数，定量估计用的是 $r/2$ 及更远的面。令横向截断趋无穷即可保序，复读数用 Hermite 内积。由于支撑半径小于 $r/4$，上述反射均有正间隙。

对两个矩阵之差用 Cauchy，再代入 (6)，得到 (2)。

## 从二次型到亲和度

令 $\eta^2=E_r^2+E_s^2+F(r)-F(s)$。由 (2) 有 $d\mu_s-d\mu_r=h\,d\nu$，$\int |h|^2 d\nu\le C\eta^2$。以三份测度之和作支配测度，令 $B$ 是 $\nu$ 的密度超过 $\mu_r$ 密度的 $2C$ 倍的部分，$C$ 取 (3) 中的常数。则 (3) 给 $\nu(B)\le 2C e_r^2$。在 $B$ 上亲和度损失至多
$$
             \int_B |h|\,d\nu\le C\eta e_r.
$$
在其余部分将两份密度差的平方除以两份密度平方根之和的平方，用 $\nu\le 2C\mu_r$，总费用至多 $2C\int |h|^2d\nu$。零除零处按零读。合并即得 (1)。最后任何只保留较早前缀或进一步粗化资料的操作都不增加左边，由条件 Cauchy 即得。

本页只读一条桥。若要把两端规范下的同图双桥总质量也传过相同区间，尚需控制双桥读数随目标改变的额外偏差。
