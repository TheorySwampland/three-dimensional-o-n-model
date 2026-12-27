# 一整张光面测度的运输界

**研究推导，待复核。** 采用[两个截面的运输界](transport.md)的 W 和符号。$\mu$ 表实际光面共同谱上的正测度，$p=\mu(\mathbb R)$。对 $t>0$，在输入 $e^{itH_0}\xi$ 上，以 $p$ 加权归一后读取**随机概率测度**
$$
                \nu_t=\frac1p\int \delta_{y/t}\,d\mu(y).
$$
其律记作 $\mathfrak m_t$，即 $\int F\,d\mathfrak m_t=p[\xi]^{-1}\langle e^{itH_0}\xi,p F(\nu_t)e^{itH_0}\xi\rangle$。$\nu_\infty$ 在标准部分用 $p^{-1}(1+z^2)^{-1}d\mathsf E(z)$，同样以 $p$ 加权归一。$p=0$ 不参与这几份概率。记
$$
         \mathcal W^2(\mathfrak m,\mathfrak n)
            =\inf_{\pi}\int W_2^2(\nu,\nu')\,d\pi(\nu,\nu')
$$
为这两份律的二次运输代价，$\pi$ 遍历其耦合。

## 结论

在[运输界](transport.md#结论)的相同域要求下，
$$
 \boxed{\quad
        \mathcal W^2(\mathfrak m_L,\mathfrak m_{L'})
           \le (1/L-1/L')
                    \frac{K_{L'}[\xi]-K_L[\xi]}{p[\xi]}
                \qquad(0<L<L'\le\infty).
            \quad}                                                  \tag{1}
$$
特别 $L'=\infty$ 时假设 $\xi\in s\mathcal H$ 且 $|K_\infty|[\xi]<\infty$，代价为 $o(1/L)$。这里比较的量含全部条件抽样及形状，单份平均测度的比较由 (1) 也可推出。以下用有限次独立抽样逼近整张随机测度，所付常数不随抽样数增加。

## 条件抽样的导数

先把 $p$ 限于正紧段。在每个谱点从 $\nu_t$ 独立抽取 $n$ 次，得到 $\mathbb R^n$ 上的概率律 $\beta_t^{(n)}=\int \nu^{\otimes n}\,d\mathfrak m_t(\nu)$。对光滑有界函数 $F$，先取实对称、紧支加常数，记
$$
          \Theta_t(F)=p\int F\,d\nu_t^{\otimes n},\qquad
          \Gamma(D,E)=-\tfrac12[D,[E,H_0]],\quad
          L_D=i[D,H_0].
$$
算子按形式读。由[归一位置统计的切开式](../modular/shape.md#先只减去均值)或[光面相位速度](../action/speed.md#结论)，$\Gamma(P_f,P_g)=P_{f'g'}/4$，高阶交换子为零。于是
$$
 \begin{aligned}
   \Gamma(\Theta_t,\Theta_t)
       &=\frac{p n^2}{4t^2}
            \int\left(\int\partial_1 F(x,x_2,\ldots,x_n)
                       d\nu_t^{\otimes(n-1)}\right)^2d\nu_t(x)\\
       &\le\frac n{4t^2}\Theta_t(|\nabla F|^2),\\
   \partial_t\Theta_t(F)&=-\frac2t\Gamma(\Theta_t(F),Q_0).
 \end{aligned}                                                       \tag{2}
$$
第一式从 $n$ 个位置变量中的一个求导，因对称性共 $n$ 份。用条件 Cauchy 后再对称化即给第二行。最后一式两边均为
$-(p/t)\int\sum_j x_j\partial_jF\,d\nu_t^{\otimes n}$。先在有限张量和上验证，$p$ 与所有算子交换，$Q_0=P_{y^2}$ 的混合式用[抛物线截断](../modular/shape.md#再除以半径)。再在固定紧集连同各阶导数作张量逼近；为说明域，可先给外盒作逐坐标紧支截断，在大周期盒上作绝对可和的 Fourier 级数。各指数乘截断的形式图界至多按频率一次增长，足够逐项相乘及求导。

写 $v_t=e^{itH_0}\xi,\ z_t=A_t^*\xi=e^{iQ_0/t}v_t$。在 $F$ 也可光滑依赖于 $t$ 时，由相位移位和 (2)，
$$
 \begin{aligned}
   \frac d{dt}\int F\,d\beta_t^{(n)}
       &=\int\partial_tF\,d\beta_t^{(n)}
                      +\frac{L_{\Theta_t(F)}[z_t]}{p[\xi]},\\
   \frac d{dt}\int F\,d\beta_t^{(n)}
       &\le
           \int\left(\partial_t F+
                        \frac n{4t^2}|\nabla F|^2\right)d\beta_t^{(n)}
                     +\frac{H_0[z_t]}{p[\xi]} .
 \end{aligned}                                                       \tag{3}
$$
第一行中 $L_{\Theta_t}[z_t]=L_{\Theta_t}[v_t]-(2/t)\Gamma(\Theta_t,Q_0)[v_t]$，正是随时间移动的统计消去的那一项。形式微分可先在 $H_0$ 算子域作，再由图连续及[平移保持根号半径域](curvature.md#把下界用在整条平移轨道上)推广。第二行用非负性给 $L_{\Theta_t}[z]\le H_0[z]+\Gamma(\Theta_t,\Theta_t)[z]$，末项为光面乘子，不受相位影响。任意非对称 $F$ 先对称化，平均后的梯度平方至多为原梯度平方的平均，故第二行仍成立。

## 有限次运输

在 $\mathbb R^n$ 上取 $d_n^2(x,y)=n^{-1}|x-y|^2$。令 $\tau=-1/t,\ \tau'=-1/L'$。对有界 Lipschitz $h$，取
$$
           F(t,x)=\sup_y\{h(y)-d_n^2(x,y)/(\tau'-\tau)\}
                                  \qquad(L\le t<L').
$$
它在 $\tau,x$ 中 Lipschitz，且在可微点满足
$\partial_\tau F+n|\nabla F|^2/4=0$。事实上极大点距 $x$ 至多 $n\operatorname{Lip}(h)(\tau'-\tau)$，可取极大点直接比较两边差商。在 $\tau$ 变量改用稍后的终点，再作时空平滑，梯度平方的凸性保证光滑后的左边不大于零。可先把 $h$ 换成远处恒定的有界 Lipschitz 逼近，这样在固定时间段上各平滑测试也在无穷远为常数。送平滑尺度、终点误差到零，再按一致有界及逐点收敛撤去远端截断，可在 (3) 取极限。因此
$$
     \int h\,d\beta_{L'}^{(n)}-\int F(L,\cdot)\,d\beta_L^{(n)}
                 \le\int_L^{L'}\frac{H_0[A_t^*\xi]}{p[\xi]}dt
                    =\frac{K_{L'}[\xi]-K_L[\xi]}{p[\xi]} .
$$
末式用[有限截面模导数](offset.md#高相位与整锥偏移)。

对 $h$ 取上确界就是两份抽样律相对于 $d_n^2/(1/L-1/L')$ 的最小耦合代价。为说明对偶适用性，先在紧盒上离散到有限网，有限运输表的线性规划对偶给一对势 $h(y),F(x)$ 满足 $h(y)-F(x)\le c d_n^2(x,y)$，$c=(1/L-1/L')^{-1}$。将 $F$ 取为相应上确界、$h$ 再取为相应下确界，可令两者都是盒上有共同 Lipschitz 界的函数。具体先把网点 $x$ 的势定义的 $\min_x(F(x)+cd_n^2(x,y))$ 延到全盒，再以上式上确界定义 $F$，原网点目标值不减。外端用最近点投影延拓 $h$，盒内取上确界不受影响。撤去有限网即得紧盒结论。对半径为 $M$ 的球用同一证明，梯度界为 $O_n(cM)$，故二阶矩尾控制撤去球截断的读数差，与[一维对偶](transport.md#从区域包含到凸代价)相同。各抽样律二阶矩由一份平均测度的二阶矩有限得到。

## 取经验测度

送 $(x_1,\ldots,x_n)$ 到经验测度 $n^{-1}\sum_j\delta_{x_j}$。按同编号配对，其 $W_2$ 距离至多为 $d_n$。在每个固定光面谱点，经验测度几乎必然弱趋该点的概率测度，由可数稠密连续测试的大数律即可。因而两边经验测度的律分别弱趋 $\mathfrak m_L,\mathfrak m_{L'}$。对耦合取弱收敛子列，代价的下半连续性给 (1)。详细地，边缘紧性给耦合紧性，$W_2^2$ 对一对概率的弱收敛下半连续，再次使用耦合紧性和非负连续的点代价即可。

撤去 $p$ 频带时，归一概率由 $p[\xi]$ 的可积尾取得极限，能量差用 $H_0[A_t^*\xi]$ 的积分及 $p$ 强交换。若 $L'\to\infty$，先在 $p$ 正紧段使用[光面探测器强收敛](../atlas/detector.md#结论)。有限多个归一读数 $\nu_{L'}(h_j)$ 在标准输入上有共同分布极限。事实上各算子一致有界，且各自的极限都保持标准部分，故其乘积亦强收敛于对应乘积。再以平均测度的二阶矩有界给随机概率的紧性，按可数稠密窗识别极限律。撤去 $p$ 带并用下半连续性和[图序极限](offset.md#高相位与整锥偏移)，即得 (1) 的整锥版本。

## 形状的代价

对每个概率样本记中心 $b$、标准差 $r$，标准化形状 $\sigma$。方差为零时形状补 $\delta_0$。任意两个这样的概率有
$$
     W_2^2(\nu,\nu')=(b-b')^2+(r-r')^2
                                  +rr' W_2^2(\sigma,\sigma').
                                                                    \tag{4}
$$
按任意耦合展开平方，中心项正交，交叉项是两份标准变量的相关乘 $rr'$。优化即得。对 $r=0$ 或 $r'=0$ 直接成立。极限侧 $r'=m/(2p)$，因[没有固定方向原子](circle.md#由区域协变读回探测器)。因此在实际输入的类时谱满足 $m/(2p)\ge a>0$ 时，(4) 还给
$$
                W_2^2(\sigma,\sigma')\le
                              (16/a^2)\,W_2^2(\nu,\nu').
$$
$r\ge a/2$ 直接用末项，其余由 $(r-r')^2\ge a^2/4$ 及形状间平方代价至多四。故整份标准化形状律的运输代价也为 $o(1/L)$，包含未截断的二阶矩。
