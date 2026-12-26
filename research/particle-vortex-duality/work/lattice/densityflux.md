# 带荷磁通的密度与相对熵极限

**研究推导，待复核。** 读真实的三维磁通光滑窗。取固定有限组紧支实一形式 $h_1,\dots,h_k$，要求它们的旋度线性无关。$J(h)$ 用 $2\pi$ 单位。先取热力学与连续极限，再考察[大质量多单极 (1)](maximal.md#结论)的极限。这里 $t=m^2$，允许该页 (2) 的实质量改动。$h_j$ 可穿过荷点。若旋度线性相关，先去掉按 Ward 完全确定的线性组合。

## 结论

以 $p$ 记给定真实外荷后 $Z=(J(h_j))_{j=1}^k$ 在 $\mathbb R^k$ 的归一密度，$\varphi$ 为如下非退化高斯的密度，
$$
               \mu_j=(u_q,h_j),\qquad
               \Sigma_{ij}=c_e^2(h_i,P_T h_j).
$$
则 $p$ 处处正，对任意 $A>0$ 及任意固定阶多重指标 $\beta$，
$$
        \boxed{\qquad
           \sup_{z\in\mathbb R^k}e^{A|z|}
                 |\partial^\beta(p-\varphi)(z)|\ \longrightarrow 0.
             \qquad}                                                \tag{1}
$$
同时有
$$
  \boxed{\qquad D(p\Vert\varphi)+D(\varphi\Vert p)
        +\int p\left|\nabla\log(p/\varphi)\right|^2\ \longrightarrow0.
          \qquad}                                                   \tag{2}
$$
结论对互离荷点紧集一致。可再乘固定实倾斜 $e^{s\cdot Z}$ 后归一，两式只须把高斯中心改成 $\mu+\Sigma s$。


## 配平点的三维窗

在 $t=0$ 真空令 $\chi_*(\xi)=E e^{i\xi\cdot Z}$。先证
$$
                   |\chi_*(\xi)|\le C_j(1+|\xi|)^{-j}
                               \qquad(j=1,2,\ldots).                \tag{3}
$$
使用[等时读数的反号方法](smooth.md#一个盒内反号)，此处是完整三维测试，无需短时间板上的算子范数。写 $u=|\xi|\ge2$，$h=\sum(\xi_j/u)h_j$。任意给定 $n$，选 $n$ 个内外留有固定余量的互离小盒，在每个内盒有紧支光滑势 $A$ 使
$$
                   \left|\int h\cdot\operatorname{curl}A\right|
                                                              \ge c>0.
$$
这是因为 $\operatorname{curl}h$ 在某一开球非零。单位球面紧，沿有限个方向邻域选取，故 $c$ 及所需光滑常数可依赖 $n$。切口 $\chi$ 在活动内区及其小余量上一，在该盒扩大区外零。给定各活动区外的原变量，$e^{iu J_N(h)}$ 的条件均值绝对值是各份 $e^{iu J_N(\chi h)}$ 条件均值绝对值的乘积。这里原格壁和余量按[给定盒外的活动积分](conditional.md#同一粗表的条件密度)选择，使余下项只读已固定的变量。

取 $a=a_H\asymp u^{-3/2}$，$\ell=-\log g_H$。对 $\chi h$ 用 $H$ 层真实面平均的读数，测试系数为 $a$ 乘粗面处的 $\chi h$，面角除以 $2\pi$。由[面平均与细格的比较](../gauge/coalescence.md)，与 $J_N(\chi h)$ 的差为参数 $Ca$ 的次高斯。

确实将粗系数展开到每枚细面，除以细步得到附近测试值的凸组合，误差 $O(a)$，再用[最细磁通界](../gauge/source.md#极限和全阶界)。把差大于 $a(1+\ell)^2$、真面不等于主角、[守卫或终点许可](translate.md#带整个活动窗口的终点)失败并作该盒坏事件。其概率为 $O(e^{-c\ell^4})$，由[实际粗相位与小规范](../diagonal/reconstruct.md#局部小规范)中次高斯尾取阈值 $C\ell^2$，联合守卫只需固定盒版本。记条件坏概率为 $b$。

沿 $A$ 将终点实键角平移 $g_H w$，其中 $g_H w$ 为 $A$ 的粗键线积分乘常数 $O(1/u)$，选到主角读数增量恰为 $\pi/u$。可行性由离散 Riemann 和趋于前述非零配对除 $2\pi$ 得到，且
$$
       \|w\|_\infty\le C\sqrt a/u,\quad
       \|w\|^2\le C/(a^2u^2),\quad
       \|dw\|^2\le C/u^2 .
$$
故由[二差损失 (3)](translate.md#相对概率损失)的逐项界，正负平移的条件终点密度比之积至少 $e^{-\beta}$，其中
$$
             \beta\le C(1+\ell)^C/(a u^2)+Ca^2 .
$$
这里用到动能代价 $\|dw\|^2$ 和其余代价 $C(1+\ell)^Cg_H^2\|w\|^2$，不使用仅限短带的范数。两次移动都在原格壁内的深处，允许集放宽至二倍阈值。


对允许集所读的未归一边缘，两个平移比各自积分至多一，边缘质量至少 $1-b$。正移比与一之差的绝对积分至多 $C\sqrt{b+\beta}$，直接以负移比控制正移比倒数，再用 Cauchy，见[反号估计 (3)–(4)](smooth.md#一个盒内反号)。因此该盒原相位条件均值的绝对值至多
$$
           C\big(\sqrt b+\sqrt\beta+u a(1+\ell)^2\big)
                       \le C\big(\sqrt b+u^{-1/5}\big).
$$
所有盒的 $b$ 均至多 $u^{-2/5}$ 时相乘得到 $C_n u^{-n/5}$，其余事件用期望和 Markov 付 $C_nu^{2/5}e^{-c\ell^4}$。以上在各固定频率下容许先送体积、再去格距，随后 $n$ 任意给出 (3)。

## 真空给统一上界

用 [Gram 不等式 (2)](../current/gram.md#同一正型的三个读法)及[真空的逐站质量序 (1)](../gauge/order.md#有限环面)。只要实际质量平方增量逐点非负，任何带荷及实倾斜的归一律 $P$ 满足
$$
              |\chi_P(\xi)|\le \chi_0(\xi)\le\chi_*(\xi),
$$
其中 $\chi_0$ 表相同质量表的无荷无倾斜特征函数。先在相同有限格上比较，再传至连续。第二步也可取冻结的零增量逐层比较，零增量极限唯一。给定任意实倾斜 $s$，其配分比及各固定频率的特征函数由[多点极限 (1)](maximal.md#结论)收敛。故 (3) 和 Fourier 反演给 $e^{s\cdot z}p(z)$ 连同全部导数全空间一致收敛。

取有限组 $s$ 使 $\max_s s\cdot z\ge A|z|$，得 (1)。

## 熵与梯度

以 $p_0$ 表相同质量表的真空密度。由[密度正性及 Hessian 界 (4)–(6)](../current/gram.md#同一正型的三个读法)，
$$
      p>0,\qquad -\nabla^2\log p\preceq K_0=-\nabla^2\log p_0(0),
                            \qquad K_0\longrightarrow\Sigma^{-1}.
$$
末项用空荷的 (1) 及真空高斯极限。由 $p(0)$ 有正下界、$\nabla\log p(0)$ 有界，沿线段积分得 $|\log p(z)|\le C(1+|z|^2)$。上界方向只需 (1) 的密度上界。用指数尾支配得双向相对熵趋零。

任取单位向量 $v$，用 $-\partial_v^2\log p\le v^{\mathsf T}K_0 v$ 得
$$
      p\,(\partial_v\log p)^2
                          \le \partial_v^2 p+p\,v^{\mathsf T}K_0v .
$$
积分，由导数尾界第一项积分为零。对各轴求和，并在交叉项分部积分，得
$$
 \int p|\nabla\log(p/\varphi)|^2
       \le \operatorname{tr}K_0
              -2\operatorname{tr}\Sigma^{-1}
               +\int p(z)|\Sigma^{-1}(z-\mu)|^2\,dz\ \to 0.
$$
以上只比较固定有限组测试的密度，未将整份随机分布上的律按相对熵等同。
