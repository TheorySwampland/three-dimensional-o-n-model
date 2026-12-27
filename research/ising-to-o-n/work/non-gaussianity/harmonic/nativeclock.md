# 双三荷按实际系数改价，混合二次矩中的改价抵消

**研究推导，待复核。** 用[弱腿三荷表](nativeweak.md#结论)的三维最近邻零场、三四分量、偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录、严格向外幂、旧桥以后的有效图 $q$ 及[额外的分离平面输入 H](nativeseed.md#所需的平面输入)。仍令 $f$ 为同固定紧盒 $K_0$ 留有正第一坐标间隙的光滑非负非零磁窗，$V_q(W,f)=1$。本页还要求一份注明的矩输入。它只用于消去同高质量及末图例外。所有位置仅在 $K_0$ 中读取，时间除以 $m=s^3 b$。

## 所用的矩及结论

令 $\nu=\mu_{W,f}^q$ 是[真实弱桥](../traceaxis/active.md#普通链的绝对时间)，$p$ 是其末图，$T_i$ 是原始时间，$I_t$ 为格点。置
$$
        \alpha=1/\sqrt2,\quad
        \gamma=d_3/d_2=\frac{\sqrt k}{\sqrt3\,b},\quad
        H_i=V_p(i,f),\quad
             \chi_i=\frac1{1+h_i+b_i+a_i} .
$$
$h_i,b_i,a_i$ 取[弱腿的三根行](nativeweak.md#结论)，$p_i=K(i,f)$ 取初图磁势。位置测度为
$$
  L=\int\delta_{I_t/s}\,dt,\qquad
       \mathcal R_\chi=\int\delta_{I_t/s}
                       \chi_{I_t}\frac{H_{I_t}}{\gamma}\,dt .
$$
以下只要求

* **M**　$\mathcal R_\chi(K_0)^2$ 在 $\nu$ 下统一可积，且
$$
       \lim_{\epsilon\downarrow0}\limsup_s\mathbb E_\nu
         \iint_{|x_1-y_1|<\epsilon}
                d\mathcal R_\chi(x)d\mathcal R_\chi(y)=0 .
                                                                    \tag{1}
$$

这是一份和[两臂高矩](../rise/string.md#结论)同类的输入，改用实际三荷单位 $\gamma$，允许在每个标记上乘 $\chi_i$。$K_0$ 可取固定有限个紧盒的并，边界零体积。则
$$
 \boxed{\begin{aligned}
    &\sup_{|w_i|\le\chi_i}\mathbb E_\nu
       \left|\frac1m\sum_{i\in sK_0}
                      w_i T_i(H_i/\gamma-p_i)\right|^2\to0,\\
    &\int_{K_0} \chi_i |a_i-h_i|\,d\mu(i)\to0,\qquad
                    a_i-h_i\to0\quad\text{依测度}.
 \end{aligned}}                                                     \tag{2}
$$
$w$ 可在给定 $q,W$ 后选择，不依赖新桥。若 M 对不带 $\chi$ 的响应成立，则 (2) 两个涉及 $\chi$ 的结论都可把 $\chi$ 改为一。无须预先把 $a_i$ 从 $W$ 的真实三荷换成普通磁行。

## 两次指定配法

在第一坐标间隔至少 $\delta s$ 的真点 $i,j$ 处，$T_{i\to j}$ 是按此顺序切两次的原始时间。设
$$
       D_{00}=1,\quad D_{10}=H_i,\quad D_{01}=H_j,\quad
                  D_{11}=\tfrac12\langle z_i z_j\bar z_f^2\rangle_p.
$$
令 $h_i^0=h_i,\ h_i^1=a_i$，上标只枚举两种数值。对于 $u,v=0,1$ 有
$$
 \boxed{\quad
    \chi_i\chi_j\left[
    \frac{\mathbb E_\nu(T_{i\to j}D_{uv})}{b^2\gamma^{u+v}}
             -\alpha^2 h_i^u K(i,j)\,p_i^u p_j^{1+v}
                     \right]\longrightarrow0
                               \quad\text{于 }L^1(d\mu(i)d\mu(j)).
       \quad}                                                       \tag{3}
$$
另有同一处的精确式
$$
      \mathbb E_\nu T_i/b=\alpha b_i p_i,\qquad
           \mathbb E_\nu (T_i H_i)/(b\gamma)=\alpha a_i p_i^2 .     \tag{4}
$$
(4) 就是[一访和续臂](increment.md#增加一根外腿)的实际切口。

为证 (3)，用[三种零方向](clockrow.md#三个零方向分开真实次序)，在 $i,j,f$ 分别放 $2+u,2+v,1+u+v$ 条腿，各组同一方向，三方向互异。三者线性独立，弱端取与 $j,f$ 正交、同 $i$ 有非零收缩的对偶颜色。它由三个方向的线性组合给出，(1) 所引[改价表](nativeweak.md#结论)对该组合仍成立，因为改价只乘与弱端的颜色内积。弱端只能接 $i$。三组同向不自配，故 $ij$ 恰一线，$if$ 有 $u$ 线，$jf$ 有 $1+v$ 线。各组内标号对称，指定配法质量相同。取出 $W\to i\to j\to f$ 作为主路，切口和余臂即是左边的 $T_{i\to j}D_{uv}$。两臂同时读时指定到两个同窗标签，因而除以二。

参考表中标号对称化时，弱端到三次位置的一条普通边由 $h_i$ 改为 $a_i$。确实[改价式 (1)](nativeweak.md#结论)的系数 $3(a_i-h_i)$ 分给三种彼此相同的指定配法。另一处 $j$ 即使是三次，也没有弱端在该处的互配，故不改价。两处的单位贡献为
$$
       d_{2+u}d_{2+v}/(b^2\gamma^{u+v})=\alpha^2.
$$
因为 $f$ 支撑与真点高度互离，所需真点以外只用普通磁槽。按[逐处费用 (9)](nativeweak.md#只在三次的位置付额外费用)，乘 $\chi_i\chi_j$ 后误差有界且依测度趋零，给出 (3)。

## 一条桥的弦与两次单独响应

每个固定间隙 $\delta>0$ 有
$$
   \mathbb E_\nu\frac1{m^2\gamma^2}
       \sum_{|i_1-j_1|>\delta s}\chi_i\chi_j T_i T_j V_p(i,j)
                  \lesssim_\delta1 .                               \tag{5}
$$
确实对 $i$ 先于 $j$ 的次序，只须把这条指定配法放入
$\langle z_i^3\bar z_j^3\bar z_W z_f\rangle_q$，$W$ 接 $i$，$f$ 接 $j$，两根内边一根为主路径段、一根为末图弦。另一序交换 $i,j$。各整表按 (2) 所引的弱腿方向上界和 $\chi_i\chi_j$ 计费，$d_3^2/(b^2\gamma^2)=1/2$。故 (5) 不需要另一份弦高矩。

在 (3) 中可以将 $D_{11}$ 换成 $H_iH_j$。按[两臂场比较](../fock/prong.md#末图上两条非弱续臂)，对每个固定 $l>0$，在概率趋一的事件上有
$$
       0\le H_iH_j-D_{11}
              \le o_s(1)H_iH_j+l^{-2} V_p(i,j)
$$
同时对全部位置成立。这里只用固定普通窗的末图四阶亏损在弱桥下趋零，见[弱桥末态](../arrival/linear.md#结论)，与 $f$ 是否覆盖 $K_0$ 无关。除以 $\gamma^2$ 再作两次带 $\chi$ 的时间积分。第一项及坏事件由 M 的统一可积性支付，最后一项用 (5) 后令 $l\to\infty$。

## 先后两处为何恰好抵消

将 (2) 第一行的平方展开，在 $i$ 先于 $j$ 时，按 (3) 及刚才的替换，四个参考项共同提出
$$
            \alpha^2 w_i w_j K(i,j)\,p_i p_j^2 .
$$
余下系数依次为
$$
  \underbrace{a_i}_{H_iH_j}
       -\underbrace{a_i}_{H_i p_j}
       -\underbrace{h_i}_{p_i H_j}
       +\underbrace{h_i}_{p_i p_j}=0 .
$$
因此不管 $a_i$ 同 $h_i$ 的关系如何，固定高度间隙外的平方展开总和趋零。反序同理。由[弱桥时间](../frame/restart.md#结论)及有界正窗覆盖，$L$ 的总量有任意固定阶矩，高度边缘在任一聚点无原子。M 给出另一份测度的同高小量。混合项也趋零，因为可在相邻几层上用离散 Cauchy，各平方和分别由两份近高度质量支付。令 $\delta\downarrow0$ 得 (2) 第一行。

在第一行取 $w_i=\chi_i\operatorname{sgn}(a_i-b_i)$，用 (4) 和 $p_i$ 的正底得
$\int\chi_i|a_i-b_i|\,d\mu\to0$。由 $b_i-h_i$ 的一次收敛得第二行。若 $a_i-h_i$ 在正体积上不趋零，可先限于 $h_i+b_i$ 有界，因两行一致可积；在此限制内 $|a_i-h_i|/(1+h_i+b_i+a_i)$ 在任一违例点均有正底，矛盾。

若 M 对不带 $\chi$ 的响应成立，先由 (4) 得 $a_i$ 的一次积分有界。对 $b_i+h_i$ 已有一致可积性。在固定高度间隙上，(3) 的证明还给出不乘 $\chi$ 的共表 $D_{11}$ 的逐点上界 $C_\delta(Z_i+Z_j)$。取 $E=\{a_i>M_0\}$，则 $\mu(E)\lesssim1/M_0$。将这个逐点上界在 $E\times E$ 上积分，至多为 $C_\delta/M_0$。两次独立响应的替换仍可用无权的 (5)，因 $Z_i$ 一次有界。间隙内用无权 M。因此
$$
       \lim_{M_0\to\infty}\limsup_s
           \mathbb E_\nu\left(\int_{I_t\in E}H_{I_t}/\gamma\,dt\right)^2=0 .
$$
由 (4) 即有 $a_i$ 的一致可积性。故 (3) 及平方展开可全部去掉 $\chi$，得到所述无权版本。
