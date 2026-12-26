# 全格轴向谱锥的幂次误差

**研究推导，待复核。** 采用[直轴和面对角的反射空间](../modular/tilt.md)及[全格轴向速度](../modular/sharp.md)。三维各向同性最近邻零场 XY、Ising 自由态均可。$e,f$ 为一对格轴，或在同一坐标面内同时转 $45^\circ$ 后的一对方向。按实际长度读转移能量 $E$ 及空间主支动量 $p$。有 $\delta,b_0>0$ 和 $C<\infty$ 使整个联合谱满足
$$
        \boxed{\qquad |p|\le E(1+C E^\delta)
                                   \qquad(0\le E\le b_0).\qquad}      \tag{1}
$$
这里先只对每一根空间格轴取幂次。对两根空间轴合成的模长已有[定性常数一](../modular/vector.md)。

## 同时传递角度和相合域

记 $u=t+ix,\ v=t-ix$，把相邻的两组轴连续读作
$u'=e^{-i\pi/4}u,\ v'=e^{i\pi/4}v$。在两组轴上用同一对有界局部函数读[低能函数 (2)](../modular/tilt.md#低能函数)，能量截止取 $b$，位置放大 $N$。记作 $F_{N,b},F'_{N,b}$，后一函数总用旋转后的变量。固定
$$
  \rho=1/64,\qquad h=\rho/16,\qquad
  I=\{v:|v-1|=\rho,\ \Im v\ge\rho/2\},\qquad
  \lambda=1-(2^{1/6}-1)h .
$$
对 $0<\epsilon\le1/4$ 写 $d=h\epsilon,\ w=u-\epsilon v$。同时维护下面两项，$\alpha>0$ 是固定常数，$C_F$ 可以依赖所用读数和迭代次数。

1. 在 $E\le b$ 上，全部上述轴都有 $|p|\le (1+\epsilon)E/(1-\epsilon)$。
2. 对全部相邻轴、任意固定读数，在
   $$
             v\in I,\qquad |w-d|\le d/2
   $$
   上有
   $$
        |F_{N,b}-F'_{N,b}|\le C_F e^{-\alpha b\epsilon N}.           \tag{2}
   $$

以 $\epsilon=1/4$ 起步。第一项给出某个共同 $b_0>0$，可取 $b_0\le1$。第二项由[交域估计](../modular/tilt.md#交域估计)选取充分小的固定 $\alpha$。确实由[管域公式 (2)](../modular/sharp.md#一步改进的几何)，在 $v\in I,\ |w-d|\le 2d$ 内，第二组轴的两项余量
$\Re(u'-\epsilon v'),\Re(v'-\epsilon u')$
分别至少为 $c d,c$，$c>0$ 一致。第一组轴在 $|v-1|\le\rho,\ |w-d|\le3d/4$ 上也有相同下界。特别在 (2) 所用区域，两组转移的实指数衰减均至少有 $c_* \epsilon N E$，某个固定 $c_*>0$，平移读数到半空间所需的有限步由 $C_F$ 吸收。

## 每次只须缩小固定比例的能量带

先用[有限阶 Taylor 估计](../modular/sharp.md#有限阶-taylor-估计)。具体地，对原轴上的反射向量取两端局部函数，按 $w=d$ 展开第一组低能函数。在 $|v-1|\le\rho$ 上系数被 $C_F d^{-k}$ 控制，在 $I$ 上还被
$$
       C_F\left((2d)^{-k}+e^{-\alpha b\epsilon N}(d/2)^{-k}\right)
$$
控制。取 $\kappa=\alpha b\epsilon/4$，$k\le\kappa N$，则在 $I$ 上可用 $2 C_F(2d)^{-k}$。在 $v=1$ 对系数取对数次平均，得 $2 C_F(2^{1/3}d)^{-k}$。因而偶次部分在半径 $r=2^{1/6}d$ 的截断和一致有界。

取固定 $0<\tau<1/2$，使 $E\le \tau b$ 时有 $r|E-p|/2\le \kappa/8$。这是可行的，因为 $r\asymp\epsilon$，$\kappa=\alpha b\epsilon/4$，且第一项给 $|p|\le 2E$。按[偶系数的正谱](../modular/sharp.md#偶系数与正谱)，得到
$$
  \int_{E\le\tau b}
     \exp\{-N[(\epsilon+d-r)(E-p)+(E+p)]/2\}\,d\nu_F(E,p)
                              \le C'_F .
$$
先令 $N\to\infty$，再用局部向量稠密性和方向反转，即得第一项在
$$
                     b'=\tau b,\qquad \epsilon'=\lambda\epsilon
$$
下成立。

## 在原来的小圆盘上换截止

缩小 $\tau$ 使 $\alpha\ge c_*\tau$。在原 (2) 所用圆盘，两份低能函数各从截止 $b$ 改到 $b'$，舍去的积分由原先两组的共同衰减界至多为 $C_F e^{-c_* b'\epsilon N}$。因而在同一圆盘得到
$$
                  |F_{N,b'}-F'_{N,b'}|
                        \le C_F e^{-c_* b'\epsilon N} .             \tag{3}
$$
固定 $v\in I$，在 $u$ 平面中新旧圆心分别为
$\epsilon'(v+h),\epsilon(v+h)$，相距
$$
          (1-\lambda)\epsilon |v+h|<d/4.
$$
因此以新圆心、半径 $d'/4$ 所作的圆盘包含在 (3) 的原圆盘中，这里 $d'=h\epsilon'$。新圆心半径 $3d'/4$ 上由刚得到的第一项有两组函数的共同常数界。直接作一次三圆估计，在半径 $d'/2$ 就有
$$
                 |F_{N,b'}-F'_{N,b'}|
                   \le C_F e^{-\theta c_* b'\epsilon N},\qquad
                       \theta=\frac{\log(3/2)}{\log3}.
$$
只须初始即取 $\alpha\le\theta c_*$，并在此后选取 $\tau$，即恢复新参数下的第二项。关键是保留前次小圆盘上的指数精度。若每轮都从固定实位移处开始传递，指数率还会随圆盘靠近管域边界而损失。

现在可用 $b_n=\tau^n b_0,\epsilon_n=\lambda^n/4$ 同时迭代。每轮只取固定 $n$ 后的 $N\to\infty$，没有要求读数常数或起用的 $N$ 随 $n$ 一致。在 $b_{n+1}<E\le b_n$ 上用该轮第一项，得 (1)，其中 $\delta=\log\lambda/\log\tau>0$。$E=0$ 时原粗谱锥已经足够。
