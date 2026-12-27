# 每个非磁物理荷上的保球测度

**研究推导，待复核。** 在[正底层](cone.md#结论)的单个伸缩不动磁场上，任取一个出现的非平凡物理特征标 $\chi$，用 $d=d_\chi>2$，$v=v_\chi$。$\mathcal K_\chi=L^2(T,q)$ 为两孔条件积的一块。下文不预设跨场的球谱逃逸。特别地，在 $d=3$ 时，[体积恒等式](../oddgain/volume.md)的可读部分及[推进的信息代价](../pulserow/escape.md)已是这一物理荷本身的性质。

## 积分与保测变换

记 $B$ 为三维单位球，用径向升算子和 $|z|<1$ 置
$$
       v_z=e^{z\cdot P}v,\qquad
       d\lambda_d(z)=c_d(1-|z|^2)^{d-3}\,d^3 z,\qquad
                              \lambda_d(B)=1 .
$$
归一常数存在因 $d>2$。有
$$
       W=\int_B v_z\,d\lambda_d(z),\qquad
       0<W<\infty\quad q|_T\text{ 几乎处处}.
$$
积分以非负函数的单调极限读取。令 $d\rho=W^2dq|_T,\ u_z=v_z/W,\ u=u_0$，于是物理空间按除以 $W$ 读为 $L^2(\rho)$，且
$$
   \boxed{\begin{aligned}
       &u>0,\qquad \int u\,d\rho=\int u^2\,d\rho=1,\\
       &\langle u_z,u_w\rangle
             =(1-2z\cdot w+|z|^2|w|^2)^{-d},\qquad
                         \int u_z\,d\rho=(1-|z|^2)^{-d},\\
       &u_z\ge0,\qquad
                    \int_B u_z\,d\lambda_d(z)=1 .
   \end{aligned}}                                                    \tag{1}
$$
$SO_0(3,1)$ 在此图为保测复合作用。$\rho$ 可数分片有限且总质量无穷。

先用[径向升降关系](../stress/radial.md#截能生成元)的同一李代数递推，适用性见[全物理生成元的带界](cone.md#热平移给出的图核心)。因 $v$ 是标量初级，沿每个单位方向 $e$ 有
$$
           \|P_e^n v\|^2=n!(2d)_n ,
$$
其中 $(b)_n=b(b+1)\cdots(b+n-1)$，$(b)_0=1$。故 $v_z$ 在球内按实参展开，任意固定阶导数在紧内集上收敛。按[保球生成元的计算](../pulserow/escape.md#群作用)，将该处标量三改为 $d$，得到
$$
     U_g v_z=\ell_g(z)^d v_{gz},\qquad
               \ell_g(z)=\frac{1-|gz|^2}{1-|z|^2}.
                                                                    \tag{2}
$$
确实 $P_e-K_e$ 的向量场仍为 $(1+|z|^2)e-2(e\cdot z)z$，标量项是 $-2d(e\cdot z)$。由[保球酉保持正锥](cone.md#结论)，$v_z$ 严格正。又 $\langle v,v_z\rangle=1$，按 (2) 把另一个点移到零即得 (1) 的二点核。取联合可测的非负版本。由 $\langle v,W\rangle=1$ 及 $v$ 严格正，$W$ 有限，严格正亦由 Fubini 得出。

原图中 $U_g$ 是角乘子代数的保正正规化酉，故为带正权的复合算子，作用可延伸到非负函数的单调极限。由 (2)、$d^3(gz)=\ell_g(z)^3d^3z$ 及 $\lambda_d$ 的权，有 $U_g W=W$。在 $L^2(\rho)$ 图中，它的角作用于是没有额外乘子，因而保持 $\rho$。这里可完全按事件域同构理解，先在 $W\le n$ 上用平方范数确定指标的测度，再递增。由 $\int u\,d\rho=1$ 及 (2) 得 (1) 其余各式。将 (1) 末项对 $\rho$ 积分，所得为 $c_d\int_B(1-|z|^2)^{-3}d^3z=\infty$。

在[稀有载体的单荷识别](part.md#体积测度的可读部分)适用时，该处 $\Pi1$ 的平方范数若为 $m$，则本文所得 $\rho$ 为该处可读层测度除以 $m$。因为该处单位向量是 $\Pi1/\sqrt m$，按体积公式其球内平均恰为常数 $1/\sqrt m$。

## 任意子球及推进

对严格内球 $B_s(a)$，将 $z\mapsto a+s z$ 分解成保球变换、同心缩小及保球变换，定义相应保正算子 $J_{a,s}$ 为三项的复合，其中同心缩率为 $r$ 的算子取 $r^D$。该分解由双曲球中心移到零得到，见[双曲坐标](../pulserow/hyperbolic.md#归一)。中心及缩率固定，剩余旋转与 $D$ 交换，所以算子与选择无关。由 (2) 和 $r^D u_z=r^d u_{rz}$，有 $J_{a,s}u_z=s^d u_{a+sz}$，故按单调极限，
$$
             J_{a,s}1=c_d\int_{B_s(a)}
                   \left(\frac{s^2-|z-a|^2}{s}\right)^{d-3}
                               u_z\,d^3z .                           \tag{3}
$$
当 $d\ge3$，有
$$
           0\le J_{a,s}1\le\int_{B_s(a)}u_z\,d\lambda_d(z).
$$
确实 $1-|z|^2-(s^2-|z-a|^2)/s$ 在 $z$ 上最小值为 $1-s-|a|^2/(1-s)>0$。所以这些算子次 Markov，任意互离子球的左侧之和至多一。$d=3$ 时逐球相等，$d>3$ 时逐球严格。$2<d<3$ 时只在 (3) 的积分域内有反向权比较，本页没有推出次 Markov 性。

对所有 $d>2$，$u_z(x)d\lambda_d(z)$ 对 $\rho$ 几乎每个 $x$ 给出球内概率。它在 $u\,d\rho$ 下的平均就是 $\lambda_d$，双曲距离有有限二阶矩。由[平方距离的严格凸性](../pulserow/escape.md#从一份角记录抽一个点)可取确定的等变内点。任一固定单位态的角概率在无限推进下逃离每个固定的有限概率参考，均匀方向的角信息有该文 (7) 的斜率二下界。相对于 $u\,d\rho$ 的相对熵下斜率至少为 $d$，因 $\lambda_d$ 关于双曲体积的密度正比于 $\operatorname{sech}^{2d}(t/2)$，在双曲距离 $t$ 处的固定半径球上至多 $C_{d,R}e^{-dt}$。对[推进判别](../pulserow/escape.md#向无穷远推进的概率代价)用同一个二值测试即可。

## 各荷共用的一阶上界

即使 $d$ 很大，仍有与 $d$ 及场无关的
$$
         \boxed{\quad
              \|\xi\|_{L^1(\rho)}\le C(1+L)\|\xi\|_2
                      \quad(\xi\in\mathbf1_{D\le L}\mathcal K_\chi).
          \quad}                                                     \tag{4}
$$
具体地对 $0<R<1$，
$$
 \begin{aligned}
    \|R^D1\|_2^2
        &= R^{2d}\int_B (1-R^4|z|^2)^{-d}\,d\lambda_d(z)\\
        &= R^{2d}\sum_{n\ge0}
              \frac{(3/2)_n(d)_n}{n!\,(d-1/2)_n} R^{4n}
          \le\frac{R^{2d}}{(1-R^4)^2}.
 \end{aligned}
$$
首行由非负换序及 (1)，次行用 $|z|^2$ 的 $\mathrm{Beta}(3/2,d-2)$ 律。$(d)_n/(d-1/2)_n$ 随 $d$ 递减，故系数至多为取 $d=2$ 得到的 $n+1$。取 $R=\exp(-1/(1+L))$，照[完整有限带的一阶估计](mass.md#全荷的一阶上界)，$|\xi|\le R^D |R^{-D}\xi|$ 即得 (4)。对固定荷，系数随 $n$ 增长为正常数乘 $n$，故指数一不能降低。
