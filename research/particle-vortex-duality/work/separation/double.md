# 真二荷两端与一次角流的联合旋转

**研究推导，待复核。** 在[真二荷共同复返列](quadrupole.md)上，带两枚真二荷的单流极限是 $O(3)$ 协变的向量测度。这里仍不假定流矩上界。与[普通两磁端的旋转](../../../ising-to-o-n/work/xy-cft/kelvin/triangle.md)相比，真二荷轴值可以小到接近 $R^{-3}$。下文先用第三动量上的投影迭代虚角估计，再在电流排最前时截断中间的二荷乘子。

## 结论

取三维最近邻零场自由 XY 在 $\beta_\chi$ 的[二荷增长纪录 (3)](quadrupole.md#先用二荷和选根)，$b_R^2=K(Re_1)$，$\sigma=(3-\epsilon)/2<3/2$。记 $p_i=e_i/2$，
$$
 D_i(a,c)=\mathrm i\left\langle
          z_{a+p_i}^2\bar z_{c+p_i}^2 j_i(0)\right\rangle ,
                 \qquad a,c\in\mathbb Z^3-p_i .
$$
以[键心的实插值](../../../ising-to-o-n/work/xy-cft/kelvin/triangle.md#键心陪集的实插值)记对应向量 $\widetilde D$。存在 $\delta>0$，当 $|a|,|c|,|a-c|$ 都在固定正倍 $R$ 之间时，对任何 $O\in O(3)$ 有
$$
        \boxed{\qquad
          \widetilde D(Oa,Oc)=O\widetilde D(a,c)
                                      +O(b_R^2 R^{-2-\delta}) .
        \qquad}                                                     \tag{1}
$$
因此[一次流 (6)](quadrupole.md#一次流的共同测度)中 $U,\bar U$ 两端的混合测度在全部位置上旋转协变，仍有电荷二的 Ward 恒等式。在同一列普通两端 $Z,\bar Z$ 的读数也旋转协变，此项直接用所引普通两磁端结论和 $g_R\gtrsim R^{-\sigma}$ 即得。没有把混合测度断言为实解析函数。

## 先在小的第三动量带迭代

取一张格轴平面，正时间用该面内的格轴或面对角，$p$ 是面内另一个方向的动量，$p'$ 属于第三轴。按实际长度记能量为 $E$。用[整步与半步](../../../ising-to-o-n/work/xy-cft/kelvin/diagonal.md#整格平移的低能乘子)的谱锥。令 $S$ 为 $\cos2\theta$ 或 $\sin2\theta$ 的单点真空向量，取 $s\le R$ 趋大及
$$
       M_s=b_R^2(R/s)^{2\sigma},\qquad
       P_D=\mathbf1_{\{|p'|\le D\}},\qquad
       W_s(y)=\mathbf1_{\{E\le c_* e^{-|y|}\}}
               e^{-\gamma s(E\cosh y+p\sinh y)}.
$$
$c_*>0$ 固定充分小，$\gamma$ 在任意正紧区间。取 $0<u<1/2$。关键是下述两式，第一式中 $A$ 是任意固定正数，
$$
 \boxed{\begin{aligned}
       \|P_D W_s(y)S\|^2&\lesssim_A D s M_s
                     &&(s^{-A}\le D\le1,\ |y|\le u\log s),\\
       \|W_s(y)S\|^2&\lesssim M_s
                     &&(|y|\le u\log s).
 \end{aligned}}                                                      \tag{2}
$$
常数对 $s\le R$ 一致。这里只要求 $R$ 是纪录，较小的 $s$ 无须是纪录。

在 $y=0$ 时，将两端自旋的实间距下取到附近整步，利用正谱。第三向平移的绝对和至多 $CsM_s$。确实位移小于 $R$ 的部分用 [二荷历史 (4)](quadrupole.md#先用二荷和选根)及位置比较，位移大于 $R$ 的部分用
$$
            K(v)\lesssim b_R^2(R/|v|)^2\qquad(|v|\ge R).
$$
后一式来自[二荷包络的外推 (4)](../../../ising-to-o-n/work/xy-cft/virial/charge.md#所有尺度)，因为 $B_R\asymp b_R$。由此第三动量的投影密度至多 $CsM_s$，得 (2) 第一式于 $y=0$。

固定 $u<\tau<1/2$，令 $a_0=0$。若第一式已证到 $|y|\le a_n\log s$，则对于 $a_n\log s\le |y|\le\tau\log s$，取
$$
       s'=(s e^{-|y|})^{1/(1-a_n)},\qquad
                   y'=\operatorname{sgn}(y)a_n\log s' .
$$
$s'$ 仍趋于无穷。此时 $s'e^{-|y'|}=s e^{-|y|}$ 而 $s'e^{|y'|}\le s e^{|y|}$。在 $W_s(y)$ 的低能带上有
$$
        s(E\cosh y+p\sinh y)
                    \ge c\,s'(E\cosh y'+p\sinh y').
$$
确实按 $E\pm p$ 展开，若长方向的系数为负，其模至多 $CE^3$，乘长步后可用 $c_*$ 小吸收到短方向。两系数均非负时直接比较。该低能带也在较低虚高的截止之内。以较小固定 $\gamma$ 应用已有估计，$D\ge s^{-A}$ 只须在 $s'$ 使用 $A'=A/(1-\tau)$。因此整条新带上有界
$$
   \|P_D W_s(y)S\|^2\lesssim D s M_s\,s^{\omega_n},
          \qquad
                \omega_n=(2\sigma-1)\frac{\tau-a_n}{1-a_n}.        \tag{3}
$$

在半径 $2\gamma s$ 上用[磁二点的角图拼接](../../../ising-to-o-n/work/xy-cft/kelvin/radial.md#非零角频率)，同时保留 $P_D$。第三轴的全部整数平移本来相同，所以不截能量时两种轴的实格读取乘同一投影后也精确相同，见[第三个动量的保留](../../../ising-to-o-n/work/xy-cft/modular/vector.md#保留第三个动量)。截能量及换档误差只用投影范数一。时间角图内的实角余弦有固定正下界，因而 (3) 控制整条带。主支用高 $\tau\log s$ 的共同截止，$\bar\partial$ 及其一次实角导数小于任意固定负幂。由四分之一转，非恒频率的模至少四。于是 $|y|\le a_{n+1}\log s$ 时，非恒频率之和至多
$$
       C D s M_s\,s^{\omega_n-4(\tau-a_{n+1})}+O_N(s^{-N}).
$$
恒频率在实轴用起步界。这里 $M_s\gtrsim s^{-2\sigma}$ 由 (4) 在格步一处给出，故任意负幂的余项可吸收。将角图的共同截止扩大至 (2) 所用的截止，费用至多 $C\exp(-c s^{1-2\tau})$。取
$$
                  a_{n+1}=\tau-\omega_n/4 .
$$
因 $2\sigma-1<2<4(1-\tau)$，$a_n$ 单调趋于 $\tau$。只须有限次即达 $u$，所以使用的 $A'$ 和 $\gamma$ 的放宽都是固定的。由此得第一式。保留一半转移给 $e^{-c s|p'|}$，在 $|p'|\in[k/s,(k+1)/s]$ 上用第一式，求和即得第二式，$|p'|>1$ 用指数尾。保留此因子只用[低能指数界](../../../ising-to-o-n/work/xy-cft/kelvin/diagonal.md#角流与自旋)。

## 中间二荷的截断

以下取 $u=2/5$，$\rho=13/8$。先只处理一张坐标平面的旋转，各点在该面的投影两两相距至少 $s$，$R^{1-\epsilon_0}\le s\le R$，$\epsilon_0>0$ 最后取小。按[三点排序和角图](../../../ising-to-o-n/work/xy-cft/kelvin/triangle.md#排序和角图)使相邻间隔夹角不超过 $2\pi/3$，每张图的两个实时间间隔至少为 $c s$。若角流不是中间点，就排在第一点。此时第二点是实的二荷分量 $A$，其作用为零层乘子，算子范数至多一。

设时间整步长为 $\ell=1$ 或 $\sqrt2$，$T=e^{-\ell E}$。取 $m=\lfloor c_0 s^{1-u}\rfloor$，$c_0$ 固定足够小，记 $B=T^m A T^m$。将其谱值截断到模至多
$$
                    H=C_*\, b_R\big(R\log R/m\big)^\rho            \tag{4}
$$
得到 $B_H$。在实格样本上，两侧空带各扣 $m$ 步。以 $B_H$ 替代 $B$ 的读数误差至多 $C e^{-cR}$。为证，令 $V$ 是右侧扣去 $m$ 步后的单枚真实二荷向量，允许整格横移及面对角时间的实际半步。则
$$
           \|B^R V\|\le
          \left[C b_R(R\log R/m)^\rho\right]^{R+1} .                 \tag{5}
$$
反射平方有 $2(R+1)$ 枚二荷，依时间排序，任意相邻两点的时间距至少 $c m$。在[二荷行和估计 (1)](../../../ising-to-o-n/work/embedding/association/harmonic-row.md#结论)用辅助距离 $h\asymp c' m/\log R$，取偶整数，$c'$ 固定充分小，则每行 $\sum h/D_{ij}\lesssim c'$。由于当前 $R$ 合格，(5) 即得，实分量按指数标签展开只付系数绝对和一。谱定理给
$$
           \|(B-B_H)V\|\le H^{1-R}\|B^R V\|,
$$
故取 $C_*$ 足够大，配上左侧有界流向量得到所述指数误差。

将 $B_H$ 作为每个角图内的固定中间插入，扣去的时间对两个间隔各用 $T^{-m}$ 乘回。只在低能截断内这样做。因为 $m\le c_0 s^{1-u}$，在虚高 $u\log s+O(1)$ 以内，每段仍留下
$$
               \exp[-c s(E e^{-|y|}+e^{|y|}(p')^2/E)]
$$
的衰减，先按拼接所需的固定高度余量取小 $c_0$ 即可。实格样本去掉初档能带以上部分时，仍有 $c s$ 空带，误差 $C e^{-cs}$。相邻两图的截断算子本身不必相同，两图在实格上均与同一原读数指数相合。因而[两个独立间隔的条带](../../../ising-to-o-n/work/xy-cft/kelvin/strips.md#相邻时间轴)的实格插值及换档估计全部保留。按[键心半步](../../../ising-to-o-n/work/xy-cft/kelvin/triangle.md#图与真实位置的相合)处理各分量的实际位移，得到高 $u\log s$ 内的周期拼接函数。先有实格误差再拼接，这里没有把 (5) 直接用于虚角态。

## 角频率与回到原测度

在角流居中时保持原始流插入。按 (2) 和[第三动量窄带 (1)](../../../ising-to-o-n/work/xy-cft/kelvin/middle.md#一组真实键权的带算子)，三个分量的角图在虚高 $y$ 的界均为
$$
                         C M_s s^{-3/2} e^{|y|}.
$$
具体地，按 $s e^{-|y|}E+s|p'|$ 的整数部分分带。两端各留一半转移给 (2)，其余部分给指数尾，流算子只付 $C s^{-3/2} e^{|y|}$ 乘两个带号的固定多项式。若角流排第一，用 (2)、(4) 及[流端的圆偏振 (2)](../../../ising-to-o-n/work/xy-cft/kelvin/diagonal.md#角流与自旋)，平面圆偏振 $F_+$ 及第三分量 $F_3$ 满足
$$
 \begin{aligned}
     |F_+(\theta+\mathrm i y)|
        &\lesssim H \sqrt{M_s}\,s^{-(3+\eta)/2} e^{\eta y/2}
                                                         &&(y\ge0),\\
     |F_+|+|F_3|
        &\lesssim H \sqrt{M_s}\,s^{-(3+\eta)/2}
                                            e^{(1+\eta/2)|y|}.
 \end{aligned}
$$
这里余下转移仍满足原文的正比例阻尼。实际半步的圆偏振合并也不受中间算子截断影响。

按[圆周频率](../../../ising-to-o-n/work/xy-cft/kelvin/triangle.md#频率)将拼接函数投影到 $1+4\mathbb Z$ 和 $4\mathbb Z$，实轴只变动任意负幂的误差。除去平面的一和第三方向的零，角流居中时余项至多 $C M_s s^{-3/2-2u}$。角流排第一时，负频从 $-3$ 开始，使用上半带的首行，正频从 $5$ 开始，第三分量从模四开始，二者使用次行。故余项至多
$$
               C H\sqrt{M_s}\,s^{-3/2-3u}+O_N(s^{-N}).
$$
代入 (4)，$3/2+(3-\rho)u=2+1/20$，$3/2+2u>2$。故 $\epsilon_0$ 足够小后，两种排序均给 $O(b_R^2 R^{-2-\delta})$。实轴回到键心陪集插值以及第三方向插值，同所引三点文。去掉投影距离限制时，沿 $(a+t e_1,c+2t e_1)$ 在 $t\asymp R^{1-\epsilon_0}$ 取固定多个互离节点，避开三种小投影；可取 $s$ 为该长度的固定小倍数。用真实分离插值的 $k$ 阶导数 $O_k(R^{-k})$，取 $k\epsilon_0>6$ 即足。三个坐标面的旋转和原格反射给 (1)。

最后将点三式换成对两磁点和流位置共同的积分。对互离位置的光滑紧支测试，先以流键心作原点，并把共同平移积分移到测试上。六重插值核的各阶矩与单位点质量相同，快速下降，故积分与原格两磁位置求和的差在定标后仍小于任意固定负幂，格点粗上界一及 $b_R^2\gtrsim R^{-2\sigma}$ 即够用。流位置线积分换中点用[逐面绝对和](../current/port.md#结论)。于是 (1) 传给所选子列的混合测度。由[各对角无质量](quadrupole.md#一次流的共同测度)推广到任意光滑紧支测试，得到结论。
